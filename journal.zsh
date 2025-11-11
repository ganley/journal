JOURNAL="$HOME/Documents/journals/journal$(date +"%Y").md"
touch $JOURNAL

TMPFILE=$(mktemp /tmp/journal.XXXXXX)
if [[ -f "$EDITOR" ]]; then
  export VISUAL="$EDITOR"
else
  export VISUAL="vi"
fi
echo "#" $(date +"%A %Y-%m-%d %H:%M") >$TMPFILE
echo >>$TMPFILE
$VISUAL $TMPFILE
if [[ -f "$TMPFILE" && -s "$TMPFILE" ]]; then
  cat $TMPFILE >>$JOURNAL
  echo >>$JOURNAL
  echo "---" >>$JOURNAL
  echo >>$JOURNAL
else
  echo "No entry; aborted"
fi

rm -f $TMPFILE
