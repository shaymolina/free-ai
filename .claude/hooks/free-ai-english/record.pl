#!/usr/bin/perl
# After each reply, saves the English words Claude put in parentheses so they are not repeated.
use strict; use warnings; use JSON::PP;
my $in = do { local $/; <STDIN> } // "";
my $data = eval { JSON::PP->new->utf8->decode($in) } or exit 0;
my $path = $data->{transcript_path} or exit 0;
my $text = $data->{last_assistant_message};
unless (defined $text) {
  open my $t, '<:encoding(UTF-8)', $path or exit 0; my @lines = split /\n/, do { local $/; <$t> }; close $t;
  @lines = @lines[-300 .. -1] if @lines > 300;
  my $j = JSON::PP->new; my @parts;
  for my $l (reverse @lines) {
    my $o = eval { $j->decode($l) } or next;
    my $type = $o->{type} // '';
    if ($type eq 'user') { my $c = $o->{message}{content}; last if !ref $c || (ref $c eq 'ARRAY' && grep { ($_->{type}//'') eq 'text' } @$c); next; }
    next unless $type eq 'assistant';
    my $c = $o->{message}{content}; next unless ref $c eq 'ARRAY';
    unshift @parts, map { $_->{text} } grep { ($_->{type}//'') eq 'text' } @$c;
  }
  $text = join "\n", @parts;
}
my %new;
while ($text =~ /[\x{0590}-\x{05FF}]["'\x{05F3}\x{05F4}]?\s*\(([A-Za-z][A-Za-z' \-]{1,40})\)/g) {
  my $w = lc $1; $w =~ s/^\s+|\s+$//g; $new{$w} = 1 if $w && $w !~ /^(beginner|intermediate|advanced)$/;
}
exit 0 unless %new;
my $home = $ENV{HOME} || $ENV{USERPROFILE} || '.';
my $dir = "$home/.claude/english-as-you-go"; mkdir "$home/.claude"; mkdir $dir;
my $file = "$dir/seen-words.txt"; my %seen;
if (open my $fh, '<:encoding(UTF-8)', $file) { while (<$fh>) { chomp; $seen{$_} = 1 } close $fh; }
my @add = grep { !$seen{$_} } sort keys %new; exit 0 unless @add;
open my $out, '>>:encoding(UTF-8)', $file or exit 0; print $out "$_\n" for @add; close $out;
exit 0;
