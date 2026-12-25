// גיבוי יומי של כל הפרויקטים מכל חשבונות ה-GitHub ל-Google Drive.
// שמים כאן מפתח אחד לכל חשבון GitHub (בין המירכאות, מופרדים בפסיק).
const TOKENS = [
  'PASTE_TOKEN_ACCOUNT_1',
  // 'PASTE_TOKEN_ACCOUNT_2',
];

const ROOT_FOLDER = 'GitHub Backups';
const RUN_HOUR = 3; // שעת הריצה היומית
const MAX_RUN_MS = 3.5 * 60 * 1000;
const FILE_MAX = 50 * 1024 * 1024; // גוגל חותכת כל הורדה ב-50MB
const PART_MAX = 40 * 1024 * 1024; // לכן פרויקט גדול נשמר בחלקים
const KEY = 'v2:';

// להריץ פעם אחת בלבד: יוצר את התזמון היומי ומריץ גיבוי ראשון.
function setup() {
  ScriptApp.getProjectTriggers().forEach(t => ScriptApp.deleteTrigger(t));
  ScriptApp.newTrigger('backupAll').timeBased().everyDays(1).atHour(RUN_HOUR).create();
  backupAll();
}

function continueBackup() {
  ScriptApp.getProjectTriggers()
    .filter(t => t.getHandlerFunction() === 'continueBackup')
    .forEach(t => ScriptApp.deleteTrigger(t));
  backupAll();
}

function backupAll() {
  const start = Date.now();
  const props = PropertiesService.getScriptProperties();
  const root = getFolder_(DriveApp.getRootFolder(), ROOT_FOLDER);
  const saved = readQueue_(root);
  const state = saved && saved.v === 2 ? saved : { v: 2, jobs: [], failed: [] };
  if (!state.jobs.length) buildQueue_(state, props);

  while (state.jobs.length) {
    if (Date.now() - start > MAX_RUN_MS) {
      writeQueue_(root, state);
      ScriptApp.newTrigger('continueBackup').timeBased().after(60 * 1000).create();
      return;
    }
    const job = state.jobs.shift();
    try {
      runJob_(root, job, state, props);
    } catch (e) {
      console.log('נכשל: ' + job.name + ' ' + (job.path || '') + ' - ' + e);
      if (state.failed.indexOf(job.name) < 0) state.failed.push(job.name);
    }
  }
  writeQueue_(root, null);
  props.setProperty('lastRun', new Date().toISOString());
  // שגיאה בסוף גורמת לגוגל לשלוח מייל על כישלון, במקום שהגיבוי ייכשל בשקט.
  if (state.failed.length) throw new Error('הגיבוי נכשל עבור: ' + state.failed.join(', '));
}

function buildQueue_(state, props) {
  TOKENS.forEach((token, t) => {
    if (!token || token.indexOf('PASTE_') === 0) return;
    for (let page = 1; ; page++) {
      const res = gh_(token, 'https://api.github.com/user/repos?affiliation=owner&per_page=100&page=' + page);
      if (res.getResponseCode() !== 200) {
        console.log('נכשל: מפתח מספר ' + (t + 1) + ' - קוד ' + res.getResponseCode());
        state.failed.push('מפתח מספר ' + (t + 1));
        return;
      }
      const repos = JSON.parse(res.getContentText());
      repos.forEach(r => {
        if (props.getProperty(KEY + r.full_name) === r.pushed_at) return; // לא השתנה מאז הגיבוי הקודם
        state.jobs.push({ k: 'repo', t: t, name: r.full_name, pushed: r.pushed_at, branch: r.default_branch });
      });
      if (repos.length < 100) return;
    }
  });
}

function runJob_(root, job, state, props) {
  if (job.k === 'repo') return startRepo_(job, state);
  if (job.k === 'zip') return saveZip_(root, job, state);
  if (job.k === 'files') return saveFiles_(root, job);
  if (job.k === 'done') return finishRepo_(root, job, state, props);
}

// הענף הראשי, ובנוסף הענף העדכני ביותר אם יש בו עבודה חדשה יותר.
function startRepo_(job, state) {
  const parts = job.name.split('/');
  const refs = branches_(job, parts);
  const main = refs.filter(b => b.name === job.branch)[0];
  const next = [];
  if (main) {
    next.push({ k: 'zip', t: job.t, name: job.name, base: parts[1], path: '', sha: main.sha, note: main.name });
    const last = refs.reduce((a, b) => (b.date > a.date ? b : a), main);
    if (last.date > main.date) {
      next.push({ k: 'zip', t: job.t, name: job.name, base: parts[1] + '__latest-branch', path: '', sha: last.sha, note: last.name });
    }
  }
  next.push({ k: 'done', name: job.name, pushed: job.pushed, started: Date.now() - 60 * 1000, empty: !main });
  state.jobs = next.concat(state.jobs);
}

function branches_(job, parts) {
  const out = [];
  let after = null;
  do {
    const res = UrlFetchApp.fetch('https://api.github.com/graphql', {
      method: 'post',
      contentType: 'application/json',
      headers: { Authorization: 'Bearer ' + TOKENS[job.t] },
      payload: JSON.stringify({
        query: 'query($o:String!,$r:String!,$a:String){repository(owner:$o,name:$r){refs(refPrefix:"refs/heads/",first:100,after:$a){pageInfo{hasNextPage endCursor} nodes{name target{oid ... on Commit{committedDate}}}}}}',
        variables: { o: parts[0], r: parts[1], a: after },
      }),
      muteHttpExceptions: true,
    });
    const body = res.getResponseCode() === 200 ? JSON.parse(res.getContentText()) : {};
    if (!body.data || !body.data.repository) throw new Error('רשימת ענפים, קוד ' + res.getResponseCode());
    const refs = body.data.repository.refs;
    refs.nodes.forEach(n => out.push({ name: n.name, sha: n.target.oid, date: n.target.committedDate }));
    after = refs.pageInfo.hasNextPage ? refs.pageInfo.endCursor : null;
  } while (after);
  return out;
}

function saveZip_(root, job, state) {
  const res = gh_(TOKENS[job.t], 'https://api.github.com/repos/' + job.name + '/zipball/' + job.sha);
  if (res.getResponseCode() !== 200) throw new Error('הורדה, קוד ' + res.getResponseCode());
  const blob = res.getBlob();
  if (isWholeZip_(blob.getBytes())) {
    save_(root, job, blob, (job.path || job.base).replace(/\//g, '__') + '.zip', !job.path);
    return;
  }
  // הקובץ נחתך: מפצלים לתיקיות משנה.
  const items = tree_(job);
  const next = items.filter(x => x.type === 'tree').map(x => (
    { k: 'zip', t: job.t, name: job.name, base: job.base, path: join_(job.path, x.path), sha: x.sha, note: job.note }));
  let group = [], size = 0;
  const flush = () => {
    if (group.length) next.push({ k: 'files', t: job.t, name: job.name, base: job.base, path: job.path, part: next.length, files: group, note: job.note });
    group = []; size = 0;
  };
  const tooBig = items.filter(x => x.type === 'blob' && x.size > FILE_MAX);
  if (tooBig.length) {
    const list = tooBig.map(x => join_(job.path, x.path)).join('\n');
    save_(root, job, Utilities.newBlob(list, 'text/plain'), (job.path || 'root').replace(/\//g, '__') + '__לא-נשמרו.txt', false);
  }
  items.filter(x => x.type === 'blob' && x.size <= FILE_MAX).forEach(x => {
    if (size + x.size > PART_MAX || group.length >= 100) flush();
    group.push({ p: x.path, s: x.sha, z: x.size });
    size += x.size;
  });
  flush();
  state.jobs = next.concat(state.jobs);
}

function isWholeZip_(bytes) {
  for (let i = bytes.length - 22; i >= Math.max(0, bytes.length - 300); i--) {
    if (bytes[i] === 80 && bytes[i + 1] === 75 && bytes[i + 2] === 5 && bytes[i + 3] === 6) return true;
  }
  return false;
}

function tree_(job) {
  const res = gh_(TOKENS[job.t], 'https://api.github.com/repos/' + job.name + '/git/trees/' + job.sha);
  if (res.getResponseCode() !== 200) throw new Error('רשימת קבצים, קוד ' + res.getResponseCode());
  const body = JSON.parse(res.getContentText());
  if (body.truncated) throw new Error('רשימת הקבצים לא מלאה');
  return body.tree;
}

function saveFiles_(root, job) {
  const blobs = job.files.map(f => {
    const res = UrlFetchApp.fetch('https://api.github.com/repos/' + job.name + '/git/blobs/' + f.s, {
      headers: { Authorization: 'Bearer ' + TOKENS[job.t], Accept: 'application/vnd.github.raw+json' },
      muteHttpExceptions: true,
    });
    if (res.getResponseCode() !== 200) throw new Error('קובץ ' + f.p + ', קוד ' + res.getResponseCode());
    const blob = res.getBlob().setName(f.p);
    if (blob.getBytes().length !== f.z) throw new Error('קובץ ' + f.p + ' לא ירד בשלמותו');
    return blob;
  });
  const prefix = (job.path || 'root').replace(/\//g, '__');
  if (blobs.length === 1 && job.files[0].z > PART_MAX) save_(root, job, blobs[0], prefix + '__' + job.files[0].p, false);
  else save_(root, job, Utilities.zip(blobs), prefix + '__files-' + job.part + '.zip', false);
}

// פרויקט קטן: קובץ אחד. פרויקט גדול: תיקייה עם חלקים. מוחקים ישן רק אחרי שהחדש נשמר.
function save_(root, job, blob, fileName, single) {
  const owner = getFolder_(root, job.name.split('/')[0]);
  const folder = single ? owner : getFolder_(owner, job.base);
  const file = folder.createFile(blob.setName(fileName));
  file.setDescription(job.note + (job.path ? ' / ' + job.path : ''));
  const same = folder.getFilesByName(fileName);
  while (same.hasNext()) {
    const f = same.next();
    if (f.getId() !== file.getId()) f.setTrashed(true);
  }
}

function finishRepo_(root, job, state, props) {
  if (state.failed.indexOf(job.name) >= 0) return; // נכשל: שומרים את הישן ומנסים שוב מחר
  if (!job.empty) {
    const parts = job.name.split('/');
    const owner = getFolder_(root, parts[0]);
    [parts[1], parts[1] + '__latest-branch'].forEach(base => {
      trashOld_(owner.getFilesByName(base + '.zip'), job.started);
      const dirs = owner.getFoldersByName(base);
      while (dirs.hasNext()) trashOld_(dirs.next().getFiles(), job.started);
    });
  }
  props.setProperty(KEY + job.name, job.pushed);
}

function trashOld_(files, before) {
  while (files.hasNext()) {
    const f = files.next();
    if (f.getDateCreated().getTime() < before) f.setTrashed(true);
  }
}

function join_(a, b) {
  return a ? a + '/' + b : b;
}

function gh_(token, url) {
  return UrlFetchApp.fetch(url, {
    headers: { Authorization: 'Bearer ' + token, Accept: 'application/vnd.github+json' },
    muteHttpExceptions: true,
  });
}

function getFolder_(parent, name) {
  const it = parent.getFoldersByName(name);
  return it.hasNext() ? it.next() : parent.createFolder(name);
}

function readQueue_(root) {
  const it = root.getFilesByName('_queue.json');
  return it.hasNext() ? JSON.parse(it.next().getBlob().getDataAsString()) : null;
}

function writeQueue_(root, state) {
  const it = root.getFilesByName('_queue.json');
  while (it.hasNext()) it.next().setTrashed(true);
  if (state) root.createFile('_queue.json', JSON.stringify(state), 'application/json');
}
