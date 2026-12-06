#!/usr/bin/perl
# Adds the English-coach rules, the user's level and the words already shown to every user message.
use strict; use warnings; use utf8; use JSON::PP;
binmode STDOUT, ':encoding(UTF-8)';

my $in = do { local $/; <STDIN> } // '';
my $data = eval { JSON::PP->new->utf8->decode($in) } || {};
my $prompt = $data->{prompt} // '';

my $home = $ENV{HOME} || $ENV{USERPROFILE} || '.';
my $dir = "$home/.claude/english-as-you-go"; mkdir "$home/.claude"; mkdir $dir;
my ($level_file, $asked_file) = ("$dir/level.txt", "$dir/asked");

my %names = (
  beginner => 'beginner', 'מתחיל' => 'beginner', 'מתחילה' => 'beginner', 1 => 'beginner',
  intermediate => 'intermediate', 'בינוני' => 'intermediate', 'בינונית' => 'intermediate', 2 => 'intermediate',
  advanced => 'advanced', 'מתקדם' => 'advanced', 'מתקדמת' => 'advanced', 3 => 'advanced',
);
my $words = join '|', map { quotemeta } sort { length $b <=> length $a } keys %names;

sub read_level { open my $f, '<', $level_file or return ''; my $l = <$f> // ''; close $f; $l =~ s/\s+//g; $l }
sub save_level { open my $f, '>', $level_file or return; print $f "$_[0]\n"; close $f; unlink $asked_file; }

my $level = read_level();
# Cloud sessions start on a fresh machine each time, so the saved level is gone: don't ask, start at intermediate.
my $cloud = ($ENV{CLAUDE_CODE_REMOTE} // '') eq 'true';
my ($just_set, $ask) = ('', 0);
my $p = $prompt; $p =~ s/^\s+|\s+$//g; $p =~ s/[.!]+$//;

if ($p =~ /english\s+level\s*[:\-]?\s*($words)?\s*$/i) {
  if (defined $1) { $level = $names{lc $1}; save_level($level); $just_set = $level; } else { $ask = 1; }
} elsif ((!$level || -e $asked_file) && $p =~ /^(?:level\s*|רמה\s*)?($words)$/i) {
  $level = $names{lc $1}; save_level($level); $just_set = $level;
} elsif (!$level && !-e $asked_file && !$cloud) {
  $ask = 2;
}
if ($ask) { open my $f, '>', $asked_file; close $f if $f; }

my %rules = (
  beginner     => 'up to 3 basic, everyday useful words (e.g. "חשוב (important)", "לנסות (try)")',
  intermediate => '1-2 slightly advanced words (e.g. "מורכב (complex)", "הזדמנות (opportunity)")',
  advanced     => '1 less common word or idiom (e.g. "לב העניין (the crux)", "בסופו של דבר (at the end of the day)")',
);
my $use = $level || 'intermediate';

my @seen;
if (open my $fh, '<:encoding(UTF-8)', "$dir/seen-words.txt") { chomp(@seen = grep { /\S/ } <$fh>); close $fh; }
@seen = @seen[-400 .. -1] if @seen > 400;

print <<"TXT";
[Free AI - English learning] Unless the user wrote "stop english" earlier in this conversation (and not "start english" since):
1. Open the reply with ONE bold line in English:
   - The user's own words are English with mistakes -> the corrected, natural sentence.
   - Hebrew or another language -> their message in natural English.
   - A long message -> only the gist in one short sentence, not everything.
   - Correct English -> no line.
   - Right-to-left fix: if the reply is in Hebrew, Arabic or another right-to-left language, start that bold line with a short label in that language, e.g. "**באנגלית:** ...". The reply's very first word must never be English, or the whole reply is shown left-to-right.
2. Then answer normally in the user's language.
3. MANDATORY, EVERY REPLY (a reply without this is a failure): User's English level: $use. Unless the whole reply is English, put the English word in parentheses after $rules{$use}, right after the Hebrew word it translates. Never use a word from the already-shown list below. Before sending, check that these parentheses are present.
4. No grammar explanations unless asked. Ignore code, links and pasted text.
Checklist before sending: (a) bold English line at the top if required, (b) parentheses with English words present in a non-English reply.
TXT
print "Already shown (do not repeat): ", join(', ', @seen), "\n" if @seen;
print "The user just set their English level to $just_set. Confirm it in one short line, in the user's language. "
    . "Then, if a request of theirs was put on hold for the level question earlier in this conversation, handle that request now in full.\n" if $just_set;
my $choose = "Ask them to choose their English level by writing one word:\n"
  . "- מתחיל (beginner): basic everyday words\n- בינוני (intermediate): slightly harder words\n- מתקדם (advanced): idioms and less common words\n"
  . "Tell them they can change it anytime by writing \"english level\".";
if ($ask == 2) {
  print "\nFIRST USE OF THE PLUGIN - THIS OVERRIDES EVERYTHING ABOVE FOR THIS REPLY ONLY:\n"
      . "Do NOT handle the user's request yet and do not open with the bold English line. Reply only with, in the user's language (Hebrew if unsure):\n"
      . "1. A short welcome: the \"Free AI - לימוד אנגלית\" plugin was installed, and from now on every reply helps them practice English.\n"
      . "2. Before we get to your request, let's set up the plugin. $choose\n"
      . "3. Say that right after they choose, you will continue with their request.\n";
} elsif ($ask) {
  print "Do NOT handle anything else in this reply. In the user's language: $choose\n";
}
