#!/usr/bin/env bash
# record_corpus.sh: record every parity-corpus case on the ORIGINAL MUMPS (VEHU) in one batch, twice,
# each batch on a fresh container from the image vehu-snap:corpus-base. One export of the README
# Part B step 1 scope before run 1 and one after it prove the inquiries changed no data, and the two
# runs must give byte-identical transcripts. It then writes the run files that src/golden.rs
# (load_corpus_run, parse_corpus_meta) and check_corpus.sh read: run-summary.txt, meta.txt and,
# last, SHA256SUMS. Every transcript is kept exactly as the original printed it: a case whose
# docker exec exits non-zero, or whose transcript shows an M runtime error, is still recorded,
# never skipped, retried or edited, and nothing is normalised.
#
# Usage (from anywhere; it changes to the crate folder rust/ifcap-po-inquiry/ itself):
#   bash tests/golden/ifcap/corpus/scripts/record_corpus.sh
# A run of 231 cases takes a while: every case starts its own session on the original, twice.
#
# Prerequisites:
#   - Docker;
#   - the image vehu-snap:corpus-base and tests/golden/ifcap/corpus/BASE.txt, both made by
#     tests/golden/ifcap/corpus/scripts/load_corpus.sh (which itself needs vehu-snap:gc-base);
#   - tests/golden/ifcap/corpus/manifest.tsv and every <id>/input.txt, made by:
#     cargo run --offline --locked --bin corpus_gen
#   - the original image worldvista/vehu:202609 in the local Docker, for its digest;
#   - captures-work/corpus/, which holds the private folder, and tests/golden/ifcap/corpus/ on one
#     file system that supports hard links: step 11 publishes every file by a hard link (ln -n),
#     and a link across two file systems fails with a cross-device error, after the runs.
#
# The team's order:
#   1. tests/golden/ifcap/corpus/scripts/load_corpus.sh
#   2. tests/golden/ifcap/corpus/scripts/record_corpus.sh     (this script)
#   3. tests/golden/ifcap/corpus/scripts/check_corpus.sh
#   4. cargo test --offline --locked
#
# Writes:  tests/golden/ifcap/corpus/<id>/transcript.txt for every case, and in
#          tests/golden/ifcap/corpus/ the run files run-summary.txt, meta.txt and SHA256SUMS;
#          scratch files under captures-work/corpus/: export-before.zwr, export-after.zwr and
#          their .err files, run1/ and run2/, and every other intermediate file in a private
#          folder record.XXXXXX that mktemp -d makes there, removed before the RESULT line and
#          kept after a FAIL; the container NAME. Before step 2's container work, it stops with a
#          FAIL when a file it reads or writes, or a folder above that file inside the crate
#          folder, is a symbolic link or of the wrong kind: each folder must be a folder, a file it
#          reads a regular file, and a file it writes absent or a regular file. Every file it
#          writes in tests/golden/ifcap/corpus/ or captures-work/corpus/ is written first as a
#          new file in the private folder and has no other name until step 11: the comparisons,
#          the paging detector and the SHA256SUMS digests read it there. Step 11 then gives each
#          its name by a hard link (ln -n), once an earlier file at that name is checked again
#          and removed. A hard link never writes through, truncates or replaces a file already
#          there, so a file that shares its inode under another name keeps its bytes; an entry
#          put at the name in between fails the link, or, when it is a folder, gets the link
#          inside it, and either stops the run. Each file published in the corpus folder must
#          then still be, as a regular file and not a symbolic link, the file it staged, a check
#          that never opens the published name, and its bytes, read through its name in the
#          private folder, must match the digests kept there unpublished; only then is
#          SHA256SUMS published, last. Before the RESULT line every published name must still be
#          its file, and SHA256SUMS and each file published in the corpus folder, read the same
#          way, must still hold those digests.
# Never writes: any database (it runs only the inquiry and the scope export), input.txt,
#          manifest.tsv, BASE.txt, tests/golden/ifcap/GC-0N/, tests/golden/ifcap/state/,
#          tests/fixtures/ or scripts/kit/.
#
# The only M commands it runs are the README start command (twice per case) and the scope export:
# twice for the evidence pair, export before and export after, and repeated by the warm-up before
# each run's first session, into scratch that is never compared. Readiness is a shell-only
# readiness probe (SPEC.md O-16) followed by that warm-up, which repeats the scope export until it
# succeeds 3 times in a row, and the start command is detected with shell tests only. No context
# probe runs, so meta.txt records the context as the constant SPEC.md O-01 answer.
#
# Exit status: 0 when the two exports and the two runs are identical, whatever was quarantined by
# the paging detector and whatever exit statuses the cases recorded; 1 on a failed prerequisite or
# operation (a FAIL: line, at once) or when a difference was collected (after every file is written).
#
# Deadlines: every Docker operation runs under a wall-clock deadline, checked once a second, and
# one still running at its deadline is stopped with every process it started (TERM, then KILL
# after a 3-s grace) and ends the run with a FAIL: line naming the operation and its deadline. No
# case session, export of the evidence pair or other Docker operation is retried, except by
# design the readiness probe, which repeats its shell check, and the warm-up, which repeats its
# scope export into scratch. The deadlines are 120 s for each docker image inspect and for the
# start-command detection; 300 s for each container restore (docker rm -f, then docker run -d),
# for the docker rm -f by id before it and for the final docker rm -f; 600 s for each readiness
# probe, which keeps its own limit; for each warm-up, 300 s by bash SECONDS from its start for its
# attempts and the 5-s pauses between them, each attempt one supervised operation (its scratch
# removal, its export capped at 64 MiB a file, and its scans) given the lesser of 60 s and what is
# left of the 300 s, a success counted only while the 300 s are not used up, and a FAIL: line
# naming the 300 s once a pause and an attempt of at least 7 s no longer fit, the 30-s wait after
# the third success being outside them; 1800 s for each of the two scope exports of the evidence
# pair; and 300 s (DEADLINE_SESSION) for each inquiry session, the README Part B step 1 start
# command run twice per case, which takes seconds. A session's ordinary exit status, whatever it
# is, is evidence; a session still running at its deadline is incomplete evidence, and its FAIL:
# line comes before anything this run recorded is published (step 11). The session the daemon
# runs in the container can outlive its stopped docker exec, so that line also names the
# docker rm -f of the container to run by hand. A FAIL or a signal stops an operation or probe
# still running the same way, within about 5 s, before the lock is removed; when it cuts a
# warm-up attempt short, or an attempt ran out of its deadline or its output reached the 64 MiB
# cap, it also tries to remove that container by its id, within the 300 s of a container removal,
# because the export the daemon runs in the container outlives the stopped docker exec, and when
# that removal fails or runs out of time it says so and names the docker rm -f to run by hand.
# Each docker ps -a of the container checks (see NAME below) has the 120 s of a docker image
# inspect.
#
# Environment (each optional):
#   NAME=vehu                                                    container name
#   BASE_IMAGE=worldvista/vehu:202609                            the original image (its digest goes to meta.txt)
#   SOURCE_REVISION=dd3fd0f3124c8178657d9fff4173c324da30f7ae     source revision written to meta.txt
# NAME is destructive: the run replaces container NAME with its own, later replaces that one for
# run 2 and removes it at the end. Before the first removal it stops with a FAIL unless no
# container has that name, or the one that has it was started from vehu-snap:gc-base or
# vehu-snap:corpus-base (or an image made from one), as docker ps -a --filter ancestor= shows.
# It keeps the id of each container it starts (OWN_ID) and addresses that container by the id
# for the readiness probe, the start-command detection, the warm-up and evidence exports and the
# removals of its own: before each restore it removes by id the container it identified, first
# the one that check accepted, then its own, and it stops with a FAIL, leaving that container as
# it is, when a container still has NAME after the removal; step 12 removes its own by id, and
# on_exit tries to remove by id the container of a warm-up attempt cut short. The restore
# itself, text load_corpus.sh shares, still begins with docker rm -f "$NAME", a removal by NAME,
# which finds no container when the check after the removal by id has just passed. The inquiry
# sessions use NAME, as meta.txt's start_command records them: NAME is checked to name that id
# just before each run's first session and again just after each session, and a FAIL stops the
# run when it does not, before anything this run recorded is published (step 11). These are
# checks, not locks: the restore's docker rm -f "$NAME" and container_started's lookup of NAME,
# text load_corpus.sh shares, act on whatever has NAME at that moment, and a NAME given to
# another container and back within one session is not seen.
# Inherited: HOME, read only when docker is not on PATH, because vc_find_docker then also looks
# for Docker Desktop's docker in $HOME/.docker/bin.

set -u
fail() { echo; echo "FAIL: $*"; exit 1; }
step() { echo; echo "== $*"; }

unset CDPATH || fail "setup: cannot unset CDPATH (read-only)"  # an inherited CDPATH must not pick the folder the relative cd below lands in
cd "$(dirname "$0")/../../../../.." || fail "setup: cannot change to the crate folder five levels above this script ($0)"
[ -f Cargo.toml ] && [ -f tests/golden/ifcap/README.md ] || fail "cannot find the crate folder (rust/ifcap-po-inquiry) five levels above this script."

KIT=scripts/kit/vehu_common.sh
[ -f "$KIT" ] || fail "$KIT not found: this script needs the committed recording kit."
. "$KIT" || fail "cannot source $KIT (status $?)"
# vc_find_docker reads HOME when docker is not on PATH, and under set -u an unset HOME would end
# the script there with no FAIL line.
if [ -z "${HOME+set}" ] && ! command -v docker >/dev/null 2>&1; then
  fail "HOME is not set and docker is not on PATH: vc_find_docker also looks for Docker Desktop's docker in \$HOME/.docker/bin; set HOME or put docker on PATH."
fi
vc_find_docker || fail "docker not found: install Docker Desktop or the Docker CLI."

NAME="${NAME:-vehu}"
BASE_IMAGE="${BASE_IMAGE:-worldvista/vehu:202609}"
SOURCE_REVISION="${SOURCE_REVISION:-dd3fd0f3124c8178657d9fff4173c324da30f7ae}"

C=tests/golden/ifcap/corpus
MANIFEST="$C/manifest.tsv"
BASE="$C/BASE.txt"
W=captures-work/corpus
CORPUS_SNAP=vehu-snap:corpus-base
GC_SNAP=vehu-snap:gc-base
TAB="$(printf '\t')"
W_ABS="$(pwd)/$W"

# restore_container <image>: replace container NAME with a fresh one started from <image>.
restore_container() {
  docker rm -f "$NAME" >/dev/null 2>&1
  # shellcheck disable=SC2046,SC2086
  docker run -d $(vc_platform_args) --name "$NAME" "$1" >/dev/null
}

# export_scope <out> <err>: export the README Part B step 1 scope from container NAME (read only).
export_scope() {
  docker exec -i "$NAME" su - vehu -c "mumps -run %XCMD '$(vc_mcmd "$VC_SCOPE_ROOTS")'" < /dev/null > "$1" 2> "$2"
}

# Deadline supervision, the same text in load_corpus.sh and record_corpus.sh. A Docker operation
# that hangs, in the daemon, the transport or the container, must end the run with a FAIL: line
# rather than hold it up, so each one runs under one of these wall-clock deadlines, in seconds.
DEADLINE_INSPECT=120    # each docker image inspect; the start-command detection
DEADLINE_CONTAINER=300  # each container restore (docker rm -f, docker run -d); docker stop; the final docker rm -f
DEADLINE_READY=600      # each readiness wait of load_corpus.sh (record_corpus.sh's probe_ready keeps its own 600)
DEADLINE_BULK=1800      # the presence check, the load, the read back, each scope export; docker commit
# JOB_PID: the process group of the operation run_bounded is running, empty when none is, so that
# the exit cleanup can stop it. BOUNDED_EXPIRED: what the last run_bounded call stopped, or empty.
JOB_PID=""
BOUNDED_EXPIRED=""

# stop_owned <target>: stop a process this run started, <target> being its pid, or -<pgid> for
# its whole process group: TERM, then KILL after a 3-s grace, checked once a second. 0 when it is
# gone; 1 when KILL has not ended it 1 s later, which means it is stuck in the kernel, and it is
# not waited for. It takes at most 5 s. Silenced as a group, so that the shell's report of the
# stopped job is not printed either.
stop_owned() {
  local target="$1" spent=0
  {
    kill -TERM -- "$target"
    while [ "$spent" -lt 3 ] && kill -0 -- "$target"; do
      sleep 1
      spent=$((spent + 1))
    done
    kill -0 -- "$target" && kill -KILL -- "$target" && sleep 1
    ! kill -0 -- "$target"
  } 2>/dev/null
}

# run_bounded <limit> <label> <command> [<arg>...]: run <command>, a function or a program, with
# standard input from /dev/null, in the background as a process group of its own (JOB_PID), and
# return its status. It takes at most <limit> s of wall-clock time in all, stopping included:
# checked once a second, the command gets <limit> s by bash SECONDS less 6 s, which are the 3-s
# grace, 1 s for KILL to take effect, 1 s by which SECONDS, counting whole seconds, can lag real
# time, and 1 s for the check. A command still running then is stopped with its whole group
# (stop_owned) and reaped, or, when KILL has not ended the group, left in JOB_PID for the exit
# cleanup; BOUNDED_EXPIRED then names <label> and <limit>, and the status is 124. It never calls
# fail, because callers send its output to files: each caller runs check_deadline straight after.
run_bounded() {
  local limit="$1" label="$2" start="$SECONDS" window rc
  shift 2
  BOUNDED_EXPIRED=""
  window=$((limit - 6))
  # Job control only while the command starts, so that it alone gets a process group of its own.
  set -m
  ( "$@" ) < /dev/null &
  JOB_PID=$!
  set +m
  while kill -0 "$JOB_PID" 2>/dev/null; do
    if [ "$((SECONDS - start))" -ge "$window" ]; then
      if stop_owned "-$JOB_PID"; then
        { wait "$JOB_PID"; } 2>/dev/null
        JOB_PID=""
        BOUNDED_EXPIRED="$label did not finish within $limit s and was stopped"
      else
        BOUNDED_EXPIRED="$label did not finish within $limit s, and KILL has not ended its process group $JOB_PID"
      fi
      return 124
    fi
    sleep 1
  done
  wait "$JOB_PID"
  rc=$?
  JOB_PID=""
  return "$rc"
}

# check_deadline: straight after a run_bounded call, stop with a FAIL: line if it ran out of time.
check_deadline() {
  [ -z "$BOUNDED_EXPIRED" ] || fail "$BOUNDED_EXPIRED"
}

# read_one_line <file>: set LINE to the one line <file> holds, ended by a line feed and at most
# 4095 characters long. 1, with nothing cut short, when <file> cannot be read, holds no line, a
# longer one, or anything after it.
read_one_line() {
  local extra=""
  LINE=""
  { IFS= read -r -n 4096 LINE && [ "${#LINE}" -lt 4096 ] && ! IFS= read -r -n 1 extra && [ -z "$extra" ]; } 2>/dev/null < "$1"
}
# End of the deadline supervision.

# Container checks, the same text in load_corpus.sh and record_corpus.sh. restore_container
# force-removes whatever container NAME names, and later steps act on it again, so NAME alone
# never makes a container this script's to remove. Before the first restore, NAME may name no
# container, or one started from vehu-snap:gc-base or vehu-snap:corpus-base, the snapshots the
# corpus scripts and the kit's capture scripts start their disposable containers from; any
# other container stops the run with a FAIL and is left as it is. After each restore the id of
# the container now named NAME is kept in OWN_ID, and each later step that changes or removes
# that container first checks that NAME still names it. Docker is asked by docker ps -a alone,
# which lists stopped containers too and runs no M command, each call under the deadline of an
# inspect; its output goes to files in P and is read only after its exit status is checked, so
# a docker ps that fails or is stopped never passes for no container. These are checks, not
# locks: a container that takes NAME between a check and the step after it is not caught.
# FOUND_ID: the container the last container_lookup found, empty for none. OWN_ID: the container
# this run started last, empty before its first restore. IMAGE_ID: set by optional_image_id.
FOUND_ID=""
OWN_ID=""
IMAGE_ID=""

# is_id_hex <text>: true when <text> is 64 lower-case hexadecimal digits, the form of a full
# container id, and of an image id after its sha256: prefix.
is_id_hex() {
  case "$1" in *[!0123456789abcdef]*) return 1;; esac
  [ "${#1}" -eq 64 ]
}

# container_lookup [<note>]: set FOUND_ID to the full id of the container named exactly NAME,
# or to empty when no container has that name. docker ps -a --filter name= takes NAME as an
# unanchored regular expression, in which a . matches any character, so it may list other names
# too: the shell keeps only a line whose comma-separated names include NAME itself. Every line
# must be a 64-digit id, one space and the names, at most 4095 characters, ended by a line feed.
# A docker ps that fails or is stopped, a line of any other form, or two containers named NAME,
# stops the run with a FAIL ending with <note>.
container_lookup() {
  local note="${1:-}" rc line="" id names matches=0
  FOUND_ID=""
  run_bounded "$DEADLINE_INSPECT" "docker ps -a for container $NAME" \
    docker ps -a --no-trunc --filter "name=$NAME" --format '{{.ID}} {{.Names}}' > "$P/container-list.out" 2> "$P/container-list.err"
  rc=$?
  [ -z "$BOUNDED_EXPIRED" ] || fail "$BOUNDED_EXPIRED$note"
  [ "$rc" -eq 0 ] || fail "cannot list the containers named $NAME (docker ps -a exited with status $rc; see $P/container-list.err)$note"
  exec 7< "$P/container-list.out" || fail "cannot read $P/container-list.out$note"
  while IFS= read -r -n 4096 -u 7 line; do
    [ "${#line}" -lt 4096 ] || fail "docker ps -a printed a line longer than 4095 characters; see $P/container-list.out$note"
    id="${line%% *}"
    names="${line#* }"
    if ! is_id_hex "$id" || [ "$names" = "$line" ] || [ -z "$names" ]; then
      fail "docker ps -a printed a line that is not a 64-digit container id, one space and its names; see $P/container-list.out$note"
    fi
    case ",$names," in
      *",$NAME,"*)
        matches=$((matches + 1))
        FOUND_ID="$id";;
    esac
  done
  exec 7<&-
  [ -z "$line" ] || fail "docker ps -a printed a last line with no line feed; see $P/container-list.out$note"
  [ "$matches" -le 1 ] || fail "docker ps -a lists $matches containers named $NAME, where Docker allows one; see $P/container-list.out$note"
  return 0
}

# container_from <id> <image id>: 0 when the container <id> was started from the image <image
# id>, 1 when it was not. docker ps -a --filter ancestor= counts the image and every image made
# from it, and matches nothing for an image that does not exist; filters of two keys must both
# match, so the output is <id> or nothing. A docker ps that fails or is stopped, or that prints
# anything else, stops the run with a FAIL.
container_from() {
  local rc
  run_bounded "$DEADLINE_INSPECT" "docker ps -a for container $1 and image $2" \
    docker ps -a --no-trunc --filter "id=$1" --filter "ancestor=$2" --format '{{.ID}}' > "$P/container-from.out" 2> "$P/container-from.err"
  rc=$?
  check_deadline
  [ "$rc" -eq 0 ] || fail "cannot check the image of container $1 (docker ps -a exited with status $rc; see $P/container-from.err)"
  [ -s "$P/container-from.out" ] || return 1
  read_one_line "$P/container-from.out" && [ "$LINE" = "$1" ] && return 0
  fail "docker ps -a for container $1 and image $2 printed something other than that id or nothing; see $P/container-from.out"
}

# container_preflight <image id>...: before the first restore, stop with a FAIL unless no
# container is named NAME, or the one named NAME was started from one of the <image id>s, the
# ids of vehu-snap:gc-base and vehu-snap:corpus-base this script could read; an empty one is
# skipped. Only such a container is a disposable copy that restore_container may remove.
container_preflight() {
  local image
  container_lookup
  if [ -z "$FOUND_ID" ]; then
    echo "container $NAME: no container has that name yet"
    return 0
  fi
  for image in "$@"; do
    [ -n "$image" ] || continue
    if container_from "$FOUND_ID" "$image"; then
      echo "container $NAME: $FOUND_ID, started from $image, which the restore replaces"
      return 0
    fi
  done
  fail "container $NAME exists (id $FOUND_ID) and was not started from vehu-snap:gc-base or vehu-snap:corpus-base, so this script will not remove it: if it is disposable, remove it by hand (docker rm -f $NAME), or set NAME to a name no container has"
}

# container_started <image id> <image>: straight after a restore from <image>, whose id is
# <image id>, stop with a FAIL unless a container is named NAME and was started from <image
# id>, then keep its id in OWN_ID and print it. restore_container sends the new id that docker
# run prints to /dev/null, so it is read back this way.
container_started() {
  container_lookup
  [ -n "$FOUND_ID" ] || fail "no container is named $NAME after the restore from $2"
  container_from "$FOUND_ID" "$1" \
    || fail "container $NAME (id $FOUND_ID) was not started from $2 ($1), so it is not the container the restore started"
  OWN_ID="$FOUND_ID"
  echo "container $NAME: id $OWN_ID, started from $2"
}

# require_own_container <operation> [<note>]: before <operation> changes or removes container
# NAME, stop with a FAIL ending with <note> unless NAME still names OWN_ID, the container this
# run started last.
require_own_container() {
  local note="${2:-}"
  container_lookup "$note"
  [ -n "$OWN_ID" ] && [ "$FOUND_ID" = "$OWN_ID" ] \
    || fail "container $NAME is no longer the container this run started (id ${OWN_ID:-none}; $NAME now names ${FOUND_ID:-no container}): refusing to $1$note"
}

# optional_image_id <image> <file name>: set IMAGE_ID to the id of <image>, sha256: and 64
# hexadecimal digits, which docker image inspect writes to P/<file name>.out, read after its
# exit status is checked; or to empty when the inspect fails or prints no such id. The image need
# not exist: a missing id only leaves its containers out of those container_preflight allows. An
# inspect still running at its deadline stops the run with a FAIL.
optional_image_id() {
  local rc
  IMAGE_ID=""
  run_bounded "$DEADLINE_INSPECT" "docker image inspect $1" \
    docker image inspect --format '{{.Id}}' "$1" > "$P/$2.out" 2> "$P/$2.err"
  rc=$?
  check_deadline
  [ "$rc" -eq 0 ] && read_one_line "$P/$2.out" || return 0
  case "$LINE" in
    sha256:*) is_id_hex "${LINE#sha256:}" && IMAGE_ID="$LINE";;
  esac
  return 0
}
# End of the container checks.


# The overrides are checked before any scratch or container work; an empty value keeps the default
# above. NAME must be a Docker container name and BASE_IMAGE an image reference, so neither holds
# white space or a control character or begins like an option. SOURCE_REVISION goes to meta.txt
# unchanged, so it must be one line with no control character. The letters are spelled out because
# a bracket range follows the locale.
ALNUM=abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789
case "$NAME" in
  ?|[!"$ALNUM"]*|*[!"$ALNUM"_.-]*)
    fail "NAME=$(printf '%q' "$NAME") is not a Docker container name: NAME may hold only letters, digits, _ . and -, at least two characters, the first a letter or digit" ;;
esac
# valid_image_ref <ref>: 0 when <ref> follows Docker's image reference grammar, 1 otherwise.
# A reference is name[:tag][@digest]. The digest follows the first @ and is algorithm:hex: the
# algorithm is letter-led runs of letters and digits joined by one + . _ or -, the hex is 32 or
# more hex digits. The tag follows a : in the last /-separated part: 1 to 128 letters, digits,
# _ . and -, not beginning with . or -. The name, at most 255 characters, is [domain/]path. Its
# first part is a domain only when a / follows it and it holds . or :, is localhost or holds an
# upper-case letter. A domain is host[:port]: the host is dot-joined parts of letters, digits and
# inner dashes, or [hex digits and :]; the port is digits. The path is /-joined components of
# lower-case letters and digits, joined inside a component by one . or _, by __, or by dashes.
valid_image_ref() {
  local lower=abcdefghijklmnopqrstuvwxyz upper=ABCDEFGHIJKLMNOPQRSTUVWXYZ digit=0123456789
  local hex=0123456789abcdefABCDEF ref="$1" algo digest tag domain host port path
  case "$ref" in
    *@*)
      digest="${ref#*@}"
      ref="${ref%%@*}"
      case "$digest" in *:*) ;; *) return 1 ;; esac
      algo="${digest%%:*}"
      digest="${digest#*:}"
      case "$algo" in
        ''|[!"$lower$upper"]*|*[+._-]|*[+._-][!"$lower$upper"]*|*[!"$lower$upper$digit"+._-]*) return 1 ;;
      esac
      case "$digest" in ''|*[!"$hex"]*) return 1 ;; esac
      [ "${#digest}" -ge 32 ] || return 1 ;;
  esac
  case "${ref##*/}" in
    *:*)
      tag="${ref##*/}"
      tag="${tag#*:}"
      case "$tag" in ''|[!"$lower$upper$digit"_]*|*[!"$lower$upper$digit"_.-]*) return 1 ;; esac
      [ "${#tag}" -le 128 ] || return 1
      ref="${ref%:*}" ;;
  esac
  [ "${#ref}" -le 255 ] || return 1
  path="$ref"
  case "$ref" in
    */*)
      domain="${ref%%/*}"
      case "$domain" in
        *[.:]*|localhost|*["$upper"]*)
          path="${ref#*/}"
          case "$domain" in
            \[*\]|\[*\]:*)
              host="${domain#\[}"
              host="${host%%\]*}"
              port="${domain#*\]}"
              case "$host" in ''|*[!"$hex:"]*) return 1 ;; esac ;;
            *)
              host="${domain%%:*}"
              port=""
              case "$domain" in *:*) port=":${domain#*:}" ;; esac
              case "$host" in ''|[.-]*|*[.-]|*..*|*.-*|*-.*|*[!"$lower$upper$digit".-]*) return 1 ;; esac ;;
          esac
          case "$port" in
            '') ;;
            :*) case "${port#:}" in ''|*[!"$digit"]*) return 1 ;; esac ;;
            *) return 1 ;;
          esac ;;
      esac ;;
  esac
  case "$path" in
    ''|/*|*/|*//*|[._-]*|*[._-]|*[._-]/*|*/[._-]*|*..*|*___*|*._*|*_.*|*.-*|*-.*|*_-*|*-_*|*[!"$lower$digit"._/-]*) return 1 ;;
  esac
  return 0
}
valid_image_ref "$BASE_IMAGE" ||
  fail "BASE_IMAGE=$(printf '%q' "$BASE_IMAGE") is not an image reference: BASE_IMAGE must be [host[:port]/]path[:tag][@algorithm:hex], with path components of lower-case letters and digits joined by one . or _, by __ or by dashes, a tag of 1 to 128 letters, digits, _ . and - not beginning with . or -, a digest of 32 or more hex digits, and at most 255 characters before the tag"
case "$SOURCE_REVISION" in
  *[[:cntrl:]]*)
    fail "SOURCE_REVISION holds a control character (a line feed, carriage return, tab or other): SOURCE_REVISION may hold only one line of printable text, which meta.txt records unchanged" ;;
  *[![:space:]]*) ;;
  *)
    fail "SOURCE_REVISION holds only white space: SOURCE_REVISION must name the source revision that meta.txt records" ;;
esac

# Path checks, the same text in load_corpus.sh and record_corpus.sh. Each path this script reads
# or writes, and each folder on the way to it from the crate folder (where the cd above lands)
# down, is checked before anything is read or written through it, so that a symbolic link or an
# entry of the wrong kind left there cannot send a read or a write outside the crate: it stops
# the run with a FAIL naming it. [ -d ] and [ -f ] follow a symbolic link, so [ -L ] is asked
# first and no link is ever followed.

# path_kind <path>: set KIND to what <path> is, never following a symbolic link: link (a symbolic
# link, dangling or not), folder, file (a regular file), other (a FIFO, device or socket) or absent.
path_kind() {
  if [ -L "$1" ]; then
    KIND=link
  elif [ -d "$1" ]; then
    KIND=folder
  elif [ -f "$1" ]; then
    KIND=file
  elif [ -e "$1" ]; then
    KIND=other
  else
    KIND=absent
  fi
}

# require_folder <path> <remedy>: stop with a FAIL unless <path> is a folder that is not a
# symbolic link. A missing <path> stops with "<path> not found: <remedy>", or passes when
# <remedy> is empty, for a folder this run makes. Returns 0.
require_folder() {
  path_kind "$1"
  case "$KIND" in
    folder) ;;
    link) fail "$1 is a symbolic link, which this script never follows: replace it with a real folder";;
    absent) [ -z "$2" ] || fail "$1 not found: $2";;
    *) fail "$1 is not a folder: move it away";;
  esac
  return 0
}

# require_folders <path> <remedy>: require_folder <folder> <remedy> on each folder of the
# relative <path>, from its first part down to <path> itself, so that no folder is looked into
# before the one that holds it has passed. Returns 0.
require_folders() {
  local rest="$1" folder=""
  while [ -n "$rest" ]; do
    folder="${folder:+$folder/}${rest%%/*}"
    case "$rest" in
      */*) rest="${rest#*/}";;
      *) rest="";;
    esac
    require_folder "$folder" "$2"
  done
}

# require_input <path> <remedy>: stop with a FAIL unless <path> is a regular file that is not a
# symbolic link, each FAIL ending with <remedy>. Returns 0.
require_input() {
  path_kind "$1"
  case "$KIND" in
    file) ;;
    link) fail "$1 is a symbolic link, which this script never reads through: remove it, then $2";;
    absent) fail "$1 not found: $2";;
    *) fail "$1 is not a regular file: move it away, then $2";;
  esac
  return 0
}

# require_output <path>: stop with a FAIL unless <path> is absent or a regular file that is not a
# symbolic link, so that writing it creates or replaces that one file. A symbolic link, dangling
# or not, a folder, a FIFO, a device or a socket stops the run. Returns 0.
require_output() {
  path_kind "$1"
  case "$KIND" in
    absent | file) ;;
    link) fail "$1 is a symbolic link, which this script never writes through: remove it";;
    *) fail "$1 is not a regular file, so it is not written: move it away";;
  esac
  return 0
}
# End of the path checks.

# captures-work and captures-work/corpus may be missing, and mkdir -p makes them, but neither may
# be a symbolic link or anything but a folder, before or after.
require_folders "$W" ""
mkdir -p "$W" || fail "cannot create $W"
require_folders "$W" "mkdir -p $W made no folder"

# One run at a time: concurrent runs would share captures-work/corpus/ and the corpus folder, and
# step 4 clears run1/ and run2/. The lock is the folder record.lock, taken by an atomic mkdir before
# any container or scratch work and holding its owner's pid. A run that cannot take it stops and
# deletes nothing. on_exit runs on every exit, after HUP, INT and TERM too, and ignores those
# signals from then on, so that a second signal cannot cut it short. It stops a readiness probe and
# the operation run_bounded runs, each still running, with stop_owned (TERM, then KILL after a 3-s
# grace, at most 5 s), reaps each one that ended and says so of one that did not. A signal can also
# land after a background job is launched and before its pid is kept in PROBE_PID or JOB_PID, so
# that neither names it: when neither named a job on entry, the last background job ($!) is stopped
# and reaped the same way, as a process group when it leads one, as each run_bounded job does, else
# alone, as a probe is, but only while jobs -rp lists it as a running job of this shell, so a pid
# that has been reaped, and may since be another process's, is never signalled. Then, when a
# warm-up attempt was cut short, by a signal or its output cap, or ran out of its deadline
# (WARM_ID), it removes that container by its id under the 300 s of a container removal, since
# the export the daemon runs in it outlives the stopped docker exec, and says whether it did,
# naming the docker rm -f to run by hand when it did not. Last, it removes the lock only when
# this run took it. It never calls fail: the exit status stays as it was.
LOCK="$W_ABS/record.lock"
LOCK_OWNED=""
on_exit() {
  trap '' HUP INT TERM
  local probe="${PROBE_PID:-}" job="${JOB_PID:-}" cand="${!:-}" listed="" p err rc
  if [ -n "${PROBE_PID:-}" ]; then
    if stop_owned "$PROBE_PID"; then
      { wait "$PROBE_PID"; } 2>/dev/null
    else
      echo "the readiness probe (pid $PROBE_PID) did not end after KILL and is left behind"
    fi
    PROBE_PID=""
  fi
  if [ -n "${JOB_PID:-}" ]; then
    if stop_owned "-$JOB_PID"; then
      { wait "$JOB_PID"; } 2>/dev/null
    else
      echo "the operation run_bounded runs as process group $JOB_PID did not end after KILL and is left behind"
    fi
    JOB_PID=""
  fi
  if [ -z "$job" ] && [ -n "$cand" ] && [ "$cand" != "$probe" ]; then
    for p in $(jobs -rp); do
      [ "$p" != "$cand" ] || listed=1
    done
  fi
  if [ -n "$listed" ]; then
    if kill -0 -- "-$cand" 2>/dev/null; then
      if stop_owned "-$cand"; then
        { wait "$cand"; } 2>/dev/null
      else
        echo "the operation run_bounded started as process group $cand just before the exit did not end after KILL and is left behind"
      fi
    elif stop_owned "$cand"; then
      { wait "$cand"; } 2>/dev/null
    else
      echo "the readiness probe (pid $cand), started just before the exit, did not end after KILL and is left behind"
    fi
  fi
  if [ -n "${WARM_ID:-}" ]; then
    err=/dev/null
    [ -z "${P:-}" ] || err="$P/exit-remove.err"
    { : > "$err"; } 2>/dev/null || err=/dev/null
    BOUNDED_EXPIRED=""
    run_bounded "$DEADLINE_CONTAINER" "the docker rm -f of container $NAME (id $WARM_ID)" \
      docker rm -f "$WARM_ID" >/dev/null 2> "$err"
    rc=$?
    if [ "$rc" -eq 0 ]; then
      echo "removed container $NAME (id $WARM_ID), so that the scope export of the warm-up attempt cut short cannot run on in it"
    else
      if [ -n "$BOUNDED_EXPIRED" ]; then
        echo "container $NAME (id $WARM_ID) was not removed: $BOUNDED_EXPIRED"
      else
        echo "container $NAME (id $WARM_ID) was not removed: docker rm -f exited with status $rc"
      fi
      [ "$err" = /dev/null ] || sed -n 1,10p "$err" 2>/dev/null
      echo "the scope export of the warm-up attempt cut short may still run in it: remove it by hand: docker rm -f $WARM_ID"
    fi
    WARM_ID=""
  fi
  [ -z "$LOCK_OWNED" ] || rm -rf "$LOCK"
}
trap on_exit EXIT
trap 'exit 129' HUP
trap 'exit 130' INT
trap 'exit 143' TERM
if mkdir "$LOCK" 2>/dev/null; then
  LOCK_OWNED=1
  printf '%s\n' "$$" > "$LOCK/pid" || fail "cannot write $LOCK/pid"
else
  [ -d "$LOCK" ] || fail "cannot create $LOCK"
  # At most 21 characters of the owner's pid file, and only from a regular file, so that
  # neither a large file nor a FIFO holds this run up. Anything but 1 to 20 digits with no
  # leading 0 counts as no pid.
  owner=""
  [ -f "$LOCK/pid" ] && { IFS= read -r -n 21 owner < "$LOCK/pid"; } 2>/dev/null
  case "$owner" in ''|0*|*[!0123456789]*) owner="" ;; esac
  [ "${#owner}" -le 20 ] || owner=""
  if [ -z "$owner" ]; then
    fail "another record_corpus.sh run is taking $LOCK (no pid written yet): wait for it. If no record_corpus.sh run is active, remove the folder by hand (rm -r $(printf '%q' "$LOCK")); recording files are untouched"
  elif [ "$owner" != "$$" ] && kill -0 "$owner" 2>/dev/null; then
    fail "another record_corpus.sh run (pid $owner) holds $LOCK: wait for it to finish, because only one run may record at a time"
  else
    fail "$LOCK is a stale lock left by an interrupted run (pid $owner, no longer running): check that no record_corpus.sh run is active, then remove the folder by hand (rm -r $(printf '%q' "$LOCK")); recording files are untouched"
  fi
fi

# P: this run's private scratch folder, made once the lock is held by mktemp -d, which gives a
# new folder of mode 0700 under a fresh name, inside the checked W, and named by an absolute path
# because step 11 uses it from inside the corpus folder and verify_sums from inside P/corpus.
# Every intermediate file goes there, so that none an earlier run, or anyone else, left in W is
# written through or read. Each file this run publishes, every transcript, run file and export
# and each file of run1/ and run2/, is also written there first, as a new file, and has that one
# name until step 11 gives it its name in C or W by publish, a hard link, once the comparisons,
# the paging detector and the digests have read it there. P/sums.digests, the copy of those
# digests, is never published: each file published in C is checked against it, read through its
# name here (verify_sums). Only the files this run is documented to keep stay in W:
# export-before.zwr, export-after.zwr and their .err files, and run1/ and run2/. A FAIL or a
# signal keeps P, since a FAIL line may name a file in it; a run that reaches its RESULT line
# removes it first, which leaves each published file under its published name, and a folder it
# cannot remove is a FAIL.
P="$(mktemp -d "$W_ABS/record.XXXXXX")" || fail "cannot create a private scratch folder in $W (mktemp -d)"
case "$P" in
  "$W_ABS"/record.?*) ;;
  *) fail "mktemp -d printed no folder name in $W: $P";;
esac
require_folder "$P" "mktemp -d printed it but made no folder"

# PROBE_PID: the process id of the readiness probe while one runs, empty otherwise, so that the
# exit cleanup can stop a probe an interrupted run would leave behind.
PROBE_PID=""
# WARM_ID: the id of the container in which a warm-up export may still run, empty otherwise.
# Every warm-up attempt sets it to OWN_ID on the line before its run_bounded call and, once
# run_bounded returns and before check_deadline, clears it only when the attempt ended within its
# limit with a warm_attempt status after which its export runs no more: 0 to 4, or 6. So it stays
# set while an attempt runs, and after one that was stopped at its deadline, one whose output
# reached its cap (WARM_CAP, status 5) or one that ended with a status warm_attempt never returns,
# each of which ends the run. Stopping an attempt's docker exec on the host, or its output cap
# cutting that docker exec short, does not stop the export the daemon runs in the container, so
# on_exit then tries to remove that container by this id, within the 300 s of a container
# removal, before the lock is removed, and when it cannot, says so and names the docker rm -f to
# run by hand.
WARM_ID=""
# probe_ready: shell-only readiness probe (SPEC.md O-16). It polls the container this run restored,
# by its id OWN_ID, every 5 s until the vehu login shell runs and finds the environment file the
# start command sources, and takes at most 600 s of wall-clock time in all, stopping a probe
# included. Each probe runs in the background and is checked once a second. Probes and pauses fill
# the first 594 s by bash SECONDS: 600 s less a 3-s grace, 1 s for KILL to take effect, 1 s by
# which SECONDS, counting whole seconds, can lag real time, and 1 s for the once-a-second check. A
# probe still running when those 594 s are up is stopped (TERM, then KILL after the 3-s grace) and
# reaped; one that KILL has not ended 1 s later is stuck in the kernel and is left to the exit
# cleanup rather than waited for. A probe that exits non-zero means not ready yet, and the pause
# after it is 5 s, or what is left of the 594 s when less. It runs no M command, so it verifies
# only the login shell and the environment file, not the database. The warm-up covers the
# database: after each successful probe_ready call, warm_up checks that the database can serve
# the scope export. 0 when ready, 1 on timeout.
probe_ready() {
  local limit=600 grace=3 start="$SECONDS" window left rc spent
  window=$((limit - grace - 3))
  while :; do
    left=$((window - (SECONDS - start)))
    [ "$left" -gt 0 ] || return 1
    docker exec "$OWN_ID" su - vehu -c 'test -f /home/vehu/etc/env' < /dev/null >/dev/null 2>&1 &
    PROBE_PID=$!
    while kill -0 "$PROBE_PID" 2>/dev/null; do
      left=$((window - (SECONDS - start)))
      if [ "$left" -le 0 ]; then
        # Silenced as a group, so the shell's report of the stopped job is not printed either.
        {
          kill -TERM "$PROBE_PID"
          spent=0
          while [ "$spent" -lt "$grace" ] && kill -0 "$PROBE_PID"; do
            sleep 1
            spent=$((spent + 1))
          done
          kill -0 "$PROBE_PID" && kill -KILL "$PROBE_PID" && sleep 1
          # Still there 1 s after KILL: not waited for, and PROBE_PID keeps it for on_exit.
          kill -0 "$PROBE_PID" || { wait "$PROBE_PID"; PROBE_PID=""; }
        } 2>/dev/null
        return 1
      fi
      sleep 1
    done
    wait "$PROBE_PID"
    rc=$?
    PROBE_PID=""
    [ "$rc" -eq 0 ] && return 0
    left=$((window - (SECONDS - start)))
    [ "$left" -gt 0 ] || return 1
    [ "$left" -le 5 ] || left=5
    sleep "$left"
  done
}

# check_export <name> <status>: the fatal checks of the scope export P/<name>.zwr, whose standard
# error is P/<name>.err and whose export_scope exited with <status>, made in steps 4 and 6, before
# step 11 publishes the two as captures-work/corpus/<name>.zwr and <name>.err: no M error, a zero
# exit status, and at least one data line. Each scan sends its output to /dev/null and never
# uses -q: grep then exits 0 for a match, 1 for none and above 1 whenever it could not read a
# file, whereas with -q it can exit 0 on a match in one file whatever it failed to read in the
# other. So a scan that cannot read a file is fatal as such, and is never taken for an M error or
# an empty export. The preview's grep is quiet on errors, which the scan before it has already
# reported.
check_export() {
  local rc
  LC_ALL=C grep -E '%YDB-E|%GTM-E' "$P/$1.zwr" "$P/$1.err" > /dev/null
  rc=$?
  case "$rc" in
    0)
      grep -hE '%YDB-E|%GTM-E' "$P/$1.zwr" "$P/$1.err" 2>/dev/null | sed -n 1,10p
      fail "$P/$1.zwr: the export printed an M error";;
    1) ;;
    *) fail "cannot scan $P/$1.zwr and $P/$1.err for M errors (grep status $rc)";;
  esac
  [ "$2" -eq 0 ] || fail "$P/$1.zwr: the export exited with status $2; see $P/$1.err"
  LC_ALL=C grep '^\^' "$P/$1.zwr" > /dev/null
  rc=$?
  case "$rc" in
    0) ;;
    1) fail "$P/$1.zwr: the export is empty; see $P/$1.err";;
    *) fail "cannot scan $P/$1.zwr for data lines (grep status $rc)";;
  esac
}

# export_own <out> <err>: export_scope from the container this run restored last, addressed by its
# id OWN_ID, never by NAME, which another container can take after the restore. The local NAME
# hides the global one from export_scope, whose body stays the text load_corpus.sh shares, so the
# kit's export command runs unchanged with the id in the name's place. It refuses to run with no
# OWN_ID. Its callers give it new paths in P, and it creates <out> and <err> under noclobber
# (set -C), so a regular file already at either path fails the export rather than being
# truncated in place. It runs only through run_bounded, whose subshell keeps the local NAME and
# set -C from the rest of the script.
export_own() {
  local NAME="$OWN_ID"
  [ -n "$NAME" ] || { echo "export_own: no container of this run is known (OWN_ID is empty), so nothing is exported" >&2; return 1; }
  set -C
  export_scope "$1" "$2"
}

# fresh_output <path>: before a file of this run is published as <path>, require_output <path>,
# then remove the entry there and check that it is gone. An earlier file at <path> is unlinked,
# never written, so a file that shares its inode under another name (a hard link), a fixture or
# an input say, keeps its bytes. In step 11 publish follows it at once, for every name, and gives
# <path> to the new file without writing through or replacing an entry put there in between.
# Steps 4 to 6 also clear the exports' names in W and each case's transcript name in C early,
# before this run's sessions, so that no earlier run's file stands there while this run records.
fresh_output() {
  require_output "$1"
  rm -f "$1" || fail "cannot remove $1, so it is not written anew"
  path_kind "$1"
  [ "$KIND" = absent ] || fail "$1 is still there ($KIND) after rm -f, so it is not written"
}

# publish <stage> <path>: give <stage>, a file this run wrote in P, its published name <path> in
# the corpus folder or W by a hard link (ln -n), once fresh_output <path> has cleared that name.
# Only step 11 calls it, after the comparisons, the paging detector and the digests have read
# <stage> under its one name in P. A hard link never writes through, truncates or replaces a file
# already at <path>: an entry other than a folder put at <path> in between, a FIFO or a symbolic
# link included, fails the link and is left as it is, whereas ln -n puts the link inside a folder
# found at <path>, which the check below rejects; either stops the run. The link adds a name and
# copies no byte, so the published file is the stage itself, and a change written through either
# name is a change to both: steps 11 and 12 therefore check the corpus files' bytes, read
# through their stages, against the digests step 11 keeps unpublished. <path> must then be a
# regular file, not a symbolic link, and the very file <stage> is. A link cannot join two file
# systems, so W, which holds P, and the corpus folder must be on one. Each pair is kept in
# PUBLISHED_STAGES and PUBLISHED_PATHS for the check of step 12. BSD ln takes -n as -h.
PUBLISHED_STAGES=()
PUBLISHED_PATHS=()
publish() {
  local why found
  if ! ln -n "$1" "$2" 2> "$P/publish.err"; then
    why="$(sed -n 1,3p "$P/publish.err" 2>/dev/null)"
    case "$why" in
      *[Cc]ross-device*)
        fail "cannot publish $1 as $2: ln -n said: $why. A hard link joins two names on one file system, so $W, which holds the private folder, and $C must be on the same file system";;
    esac
    fail "cannot publish $1 as $2 (ln -n): ${why:-ln printed no cause}"
  fi
  path_kind "$2"
  if [ "$KIND" = file ] && [ "$2" -ef "$1" ]; then
    PUBLISHED_STAGES+=("$1")
    PUBLISHED_PATHS+=("$2")
    return 0
  fi
  case "$KIND" in
    file) found="another regular file";;
    link) found="a symbolic link";;
    folder) found="a folder";;
    absent) found="nothing";;
    *) found="a FIFO, device or socket";;
  esac
  fail "$2 is $found, not the file $1 that was published as it: an entry was put at $2 while it was published"
}

# WARM_CAP: the cap, in bytes, on each file a warm-up attempt writes: 64 MiB (67108864 bytes), so
# that an export that runs away cannot fill the scratch folder. The scope export holds about
# 1.4 MB: the GC captures' db-before.zwr, exports of the same scope from world A, hold 1,200,849
# bytes each, and corpus.zwr adds 152,321 bytes of corpus nodes.
WARM_CAP=67108864
# warm_attempt <out> <err> <note>: one warm-up attempt, the whole of it run by the one run_bounded
# call warm_up makes for it, so that the attempt's deadline covers its scratch removal, its export
# and its scans. It removes <out>, <err> and <note>; caps every file it writes at WARM_CAP bytes
# with ulimit -f, which counts 1024-byte blocks, but 512-byte ones in the POSIX mode of newer
# bash, so in POSIX mode the count is taken for 512-byte blocks and the limit is never below
# WARM_CAP; runs export_own <out> <err>; then checks, in this order, that neither output reached
# WARM_CAP bytes, that neither holds an M error, that the export exited 0 and that <out> holds a
# data line. Each size is taken as read_capped takes it, by wc -c with the path, which begins with
# /, as an argument. Each scan sends its output to /dev/null and never uses -q: grep then exits 0
# for a match, 1 for none and above 1 whenever it could not read a file, whereas with -q it can
# exit 0 on a match in one file whatever it failed to read in the other. It runs in run_bounded's
# subshell, which alone keeps the cap and the noclobber export_own turns on, and it never calls
# fail there. Its status is the outcome, and <note> holds one line for the caller where the
# status alone does not say enough:
#   0  success;
#   1  an M error (%YDB-E or %GTM-E) in <out> or <err>;
#   2  the export exited non-zero; <note> holds its exit status;
#   3  <out> holds no data line, none beginning with ^;
#   4  a scratch file could not be removed or written, or the cap could not be set; <note> says so;
#   5  <out> or <err> reached the cap; <note> names it;
#   6  a scan failed: a grep status above 1, or wc -c gave no byte count; <note> says which.
# 1 to 3 start the count of successes again; 4 to 6 are fatal.
warm_attempt() {
  local out="$1" err="$2" note="$3" blocks rc scan f size
  rm -f "$out" "$err" "$note" \
    || { printf '%s\n' "cannot remove $out, $err and $note, so the attempt does not write them anew" > "$note"; return 4; }
  blocks=$((WARM_CAP / 1024))
  case ":$SHELLOPTS:" in *:posix:*) blocks=$((WARM_CAP / 512));; esac
  ulimit -f "$blocks" \
    || { printf '%s\n' "cannot cap the files it writes at $WARM_CAP bytes (ulimit -f $blocks)" > "$note"; return 4; }
  export_own "$out" "$err"
  rc=$?
  for f in "$out" "$err"; do
    size="$(LC_ALL=C wc -c "$f")" \
      || { printf '%s\n' "cannot take the size of $f (wc -c), so it is not scanned" > "$note"; return 6; }
    size="${size#"${size%%[! ]*}"}"
    size="${size%%[!0123456789]*}"
    [ -n "$size" ] || { printf '%s\n' "wc -c gave no byte count for $f, so it is not scanned" > "$note"; return 6; }
    [ "$size" -lt "$WARM_CAP" ] \
      || { printf '%s\n' "$f reached the $WARM_CAP-byte (64 MiB) cap on a warm-up scratch file" > "$note"; return 5; }
  done
  LC_ALL=C grep -E '%YDB-E|%GTM-E' "$out" "$err" > /dev/null
  scan=$?
  case "$scan" in
    0) return 1;;
    1) ;;
    *) printf '%s\n' "cannot scan $out and $err for M errors (grep status $scan)" > "$note"; return 6;;
  esac
  if [ "$rc" -ne 0 ]; then
    printf '%s\n' "$rc" > "$note" || return 4
    return 2
  fi
  LC_ALL=C grep '^\^' "$out" > /dev/null
  scan=$?
  case "$scan" in
    0) return 0;;
    1) return 3;;
    *) printf '%s\n' "cannot scan $out for data lines (grep status $scan)" > "$note"; return 6;;
  esac
}

# warm_up: the database warm-up that follows each successful probe_ready call (SPEC.md O-16). The
# database can still fail an M command after the shell probe passes, so before the first session
# of each run this repeats export_scope, the scope export of steps 4 and 6 and no other M command,
# on the restored container by its id (export_own), into P/warm-up.zwr and P/warm-up.err, until it
# succeeds 3 times in a row. A success is what check_export requires, in its order: no M error, a
# zero exit status and at least one data line. A non-zero exit status, a reported M error or a
# missing data line is no FAIL but starts the count again. A grep error status, an output that
# reaches WARM_CAP, any other scratch failure, a failed pause or wait, an attempt that runs out of
# its deadline, and the 300 s running out each end the run with a FAIL: line.
# Timing is by bash SECONDS, which counts whole seconds and so can lag real time by 1 s, which
# every check below allows for. The warm-up has 300 s from its start for its attempts and the
# pauses between them. Once an attempt is evaluated and the count is short of 3, it pauses 5 s,
# having first checked that the pause and an attempt of at least 7 s still fit in the 300 s; 7 s
# is the least limit worth giving run_bounded, which keeps 6 s of any limit for stopping. After
# the pause the attempt gets the lesser of 60 s and what is left of the 300 s. When the pause and
# a 7-s attempt do not fit, or less than 7 s is left after the pause, the run stops with a FAIL
# naming the 300 s. Each attempt is one run_bounded call of warm_attempt, so its scratch removal,
# capped export and scans all run within its limit, and check_deadline follows straight after: an
# attempt that runs out of its limit ends the run. A success counts only while the 300 s are not
# used up, checked once the attempt is evaluated, the third success included. After the third
# success in a row it waits 30 s, outside the 300 s. Its exports are scratch, never compared.
warm_up() {
  local most=60 least=7 budget=300 pause=5 need=3 settle=30 deadline gap=0 attempt=0 streak=0
  local left limit rc outcome note="$P/warm-up.note"
  deadline=$((SECONDS + budget))
  while [ "$streak" -lt "$need" ]; do
    [ "$((SECONDS + 1 + gap + least))" -le "$deadline" ] \
      || fail "warm-up: the scope export of container $NAME did not succeed $need times in a row within $budget s: after $attempt attempts ($streak successes in a row at the end), a further ${gap}-s pause and an attempt of at least $least s would end past the $budget s; see $P/warm-up.err"
    sleep "$gap" || fail "warm-up: the ${gap}-s pause before attempt $((attempt + 1)) failed (sleep status $?)"
    attempt=$((attempt + 1))
    left=$((deadline - SECONDS - 1))
    [ "$left" -ge "$least" ] \
      || fail "warm-up: the scope export of container $NAME did not succeed $need times in a row within $budget s: after the pause before attempt $attempt, less than the $least s an attempt needs is left of the $budget s; see $P/warm-up.err"
    limit="$most"
    [ "$left" -ge "$most" ] || limit="$left"
    WARM_ID="$OWN_ID"
    run_bounded "$limit" "warm-up attempt $attempt (the scope export of container $NAME, id $OWN_ID, given $limit s: the lesser of $most s and what was left of the warm-up's $budget s)" \
      warm_attempt "$P/warm-up.zwr" "$P/warm-up.err" "$note"
    rc=$?
    # WARM_ID stays set, for on_exit to remove the container, unless the attempt ended within its
    # limit with a warm_attempt status after which its export runs no more: 0 to 4, or 6.
    [ -n "$BOUNDED_EXPIRED" ] || case "$rc" in 0|1|2|3|4|6) WARM_ID="";; esac
    check_deadline
    case "$rc" in
      0) outcome=success;;
      1) outcome="an M error";;
      2)
        read_one_line "$note" || LINE=""
        case "$LINE" in
          ''|*[!0123456789]*) fail "warm-up attempt $attempt: the scope export exited non-zero, and $note does not hold its exit status";;
        esac
        outcome="exit status $LINE";;
      3) outcome="no data line";;
      4|5|6)
        # On 5 WARM_ID is still set: the export can outlive the docker exec the cap cut short.
        read_one_line "$note" || fail "warm-up attempt $attempt failed (status $rc) and wrote no cause to $note"
        fail "warm-up attempt $attempt: $LINE";;
      *) fail "warm-up attempt $attempt ended with status $rc, which is none of warm_attempt's outcomes; see $P/warm-up.err";;
    esac
    if [ "$outcome" = success ]; then
      [ "$((SECONDS + 1))" -le "$deadline" ] \
        || fail "warm-up: attempt $attempt succeeded only once the $budget s were used up, so it is not counted: the scope export of container $NAME did not succeed $need times in a row within $budget s"
      streak=$((streak + 1))
    else
      streak=0
    fi
    echo "warm-up attempt $attempt (given $limit s): $outcome, $streak of $need in a row"
    gap="$pause"
  done
  echo "warm-up: $need successes in a row; waiting $settle s"
  sleep "$settle" || fail "warm-up: the ${settle}-s wait after the third success failed (sleep status $?)"
}

# read_capped <file> <budget> <line bound> <handler> <remedy>: read <file> once, line by line, on
# descriptor 6, and call <handler> <line number> <line> for each line, its newline removed. An
# unterminated last line is a line too; an empty file calls nothing. Lengths are byte counts
# (LC_ALL=C). A file larger than <budget> bytes stops before it is read, and a line longer than
# <line bound> bytes, a bound the caller keeps below <budget>, stops when it is reached, so no
# read takes more than <line bound> + 1 bytes. The bytes read are counted against the size taken
# before reading: the run stops once they pass it, because the file grew, and at the end unless
# they equal it, because a NUL byte (which bash drops), a failed read or a change cut them short.
# Nothing is truncated: every stop is a FAIL naming <file> and ending with <remedy>.
# The size is taken by wc -c with <file> as an argument, never on its standard input: the wc of
# macOS, of GNU coreutils and of uutils coreutils then takes the count from the file's size and
# reads at most its last block, whereas uutils coreutils wc (Ubuntu 25.10's) reads a standard
# input to its end. Both callers pass a path in the corpus folder C, which begins with tests/,
# never with -, so wc never takes it for an option.
read_capped() {
  local LC_ALL=C file="$1" budget="$2" bound="$3" handler="$4" remedy="$5" size line="" n=0 total=0
  size="$(LC_ALL=C wc -c "$file")" || fail "cannot take the size of $file: $remedy"
  # The count alone: wc prints <count> <file>, the count padded with leading spaces on macOS, so
  # the spaces are dropped and the digits before the next byte kept, never one of <file>'s.
  size="${size#"${size%%[! ]*}"}"
  size="${size%%[!0123456789]*}"
  case "$size" in ''|*[!0123456789]*) fail "wc -c gave no byte count for $file: $size";; esac
  [ "$size" -le "$budget" ] || fail "$file holds $size bytes, more than its budget of $budget bytes: $remedy"
  exec 6< "$file" || fail "cannot read $file: $remedy"
  while IFS= read -r -n "$((bound + 1))" -u 6 line; do
    n=$((n + 1))
    [ "${#line}" -le "$bound" ] || fail "line $n of $file is longer than $bound bytes: $remedy"
    total=$((total + ${#line} + 1))
    [ "$total" -le "$size" ] || fail "$file grew while it was read, past the $size bytes it held before: $remedy"
    "$handler" "$n" "$line"
  done
  exec 6<&-
  total=$((total + ${#line}))
  [ "$total" -eq "$size" ] \
    || fail "read $total of the $size bytes of $file: it holds a NUL byte, could not be read whole or changed while it was read: $remedy"
  [ -z "$line" ] || "$handler" "$((n + 1))" "$line"
}

step "1. Prerequisites"
# BASE.txt and manifest.tsv are read by read_capped within the budgets src/golden.rs uses:
# 64 KiB (65536 bytes), its budget for BASE.txt, which load_corpus.sh writes as eight short
# key=value lines, and 1 MiB (1048576 bytes), its budget for input.txt and transcript.txt, for
# manifest.tsv, which corpus_gen writes as 232 lines and 105,241 bytes, the longest 1531 bytes.
# A BASE.txt line may fill its budget but for its newline. A manifest line may hold at most
# 16384 bytes, over ten times the longest, because the row checks below take time that grows
# with the square of a line's length, and the bound keeps each line's checks short.
BASE_BUDGET=65536
BASE_LINE_BOUND=65535
MANIFEST_BUDGET=1048576
MANIFEST_LINE_BOUND=16384
# The path checks, before step 2's container work: the corpus folder and the folders above it
# here, then each file as it is first read, BASE.txt and manifest.tsv, and after the manifest
# every case folder and file and every run file and scratch export this run writes.
require_folders "$C" "run cargo run --offline --locked --bin corpus_gen first"
require_input "$BASE" "run tests/golden/ifcap/corpus/scripts/load_corpus.sh first"
# base_line <line number> <line>: take the snapshot_id= and export_sha256= values, each the rest
# of its line after the key, exactly. A key given twice stops the run, since either value could
# be the one meant.
BASE_SNAP_ID=""
BASE_SNAP_LINE=""
BASE_EXPORT_SHA=""
BASE_SHA_LINE=""
base_line() {
  case "$2" in
    snapshot_id=*)
      [ -z "$BASE_SNAP_LINE" ] || fail "$BASE holds snapshot_id= more than once (lines $BASE_SNAP_LINE and $1): run load_corpus.sh again"
      BASE_SNAP_LINE="$1"
      BASE_SNAP_ID="${2#snapshot_id=}" ;;
    export_sha256=*)
      [ -z "$BASE_SHA_LINE" ] || fail "$BASE holds export_sha256= more than once (lines $BASE_SHA_LINE and $1): run load_corpus.sh again"
      BASE_SHA_LINE="$1"
      BASE_EXPORT_SHA="${2#export_sha256=}" ;;
  esac
}
read_capped "$BASE" "$BASE_BUDGET" "$BASE_LINE_BOUND" base_line "run load_corpus.sh again"
[ -n "$BASE_SNAP_ID" ] || fail "$BASE holds no snapshot_id= value: run load_corpus.sh again"
[ -n "$BASE_EXPORT_SHA" ] || fail "$BASE holds no export_sha256= value: run load_corpus.sh again"
require_input "$MANIFEST" "run cargo run --offline --locked --bin corpus_gen first"
# The manifest is read once by read_capped, so a failed or short read stops here, and each line is
# split into cells by parameter expansion only, so no word splitting or globbing touches a cell.
# Its cases are held in the index-aligned arrays IDS and CLASSES, in manifest order. read_capped
# reads on descriptor 6, and its read loop, with the handler it calls, runs no docker command, so
# nothing in it competes for standard input; every loop below walks those arrays, never a
# `while read` over standard input, which each `docker exec -i` would consume. Empty lines
# at the end of the file are ignored; an empty line before a later line is a row, and a bad one.
HEADER_TABS=""
COUNT=0
BAD=""
BAD_COUNT=0
BAD_SHOWN=20
EMPTY_FROM=""
SEEN=" "
IDS=()
CLASSES=()
# bad_row <line number>: count a bad manifest row in BAD_COUNT, and keep the line numbers of the
# first BAD_SHOWN in BAD for the FAIL line, which says how many more there are, so that BAD stays
# small however many rows are bad.
bad_row() {
  BAD_COUNT=$((BAD_COUNT + 1))
  [ "$BAD_COUNT" -gt "$BAD_SHOWN" ] || BAD="$BAD $1"
}
# is_case_id WORD: whether WORD, as a whole, is one of the 231 ids of the series of
# golden::corpus_case_ids(): CP-001 to CP-200, CE-01 to CE-26 and CR-01 to CR-05, the ids
# corpus_case_known in src/golden.rs and is_case_id in check_corpus.sh accept and no other. The
# digits are listed so that no locale widens the range.
is_case_id() {
  case "$1" in
    CP-00[123456789] | CP-0[123456789][0123456789]) return 0 ;;
    CP-1[0123456789][0123456789] | CP-200) return 0 ;;
    CE-0[123456789] | CE-1[0123456789] | CE-2[0123456]) return 0 ;;
    CR-0[12345]) return 0 ;;
  esac
  return 1
}
# manifest_line <line number> <line>: check one manifest line and add a good row's case to IDS and
# CLASSES, or count it with bad_row. A run of empty rows is held, at no cost per row, as the
# number of its first line, EMPTY_FROM, until a later line shows the run is not at the end and
# makes each of them a bad row.
manifest_line() {
  if [ -z "$2" ] && [ "$1" -gt 1 ]; then
    [ -n "$EMPTY_FROM" ] || EMPTY_FROM="$1"
    return 0
  fi
  local line="$2" tabs id cells class ok
  tabs="${line//[!$TAB]/}"
  id="${line%%"$TAB"*}"
  cells="${line#*"$TAB"}"
  class="${cells%%"$TAB"*}"
  # Line 1 is the manifest's eight-column header, byte for byte as corpus_gen writes it, so a
  # renamed, missing or extra column, or a trailing space, TAB or CR, stops the run here.
  if [ "$1" -eq 1 ]; then
    [ "$line" = "case${TAB}class${TAB}seed${TAB}order_ien${TAB}c_value${TAB}item_count${TAB}tags${TAB}expected_branch" ] \
      || fail "$MANIFEST line 1 is not the header case<TAB>class<TAB>seed<TAB>order_ien<TAB>c_value<TAB>item_count<TAB>tags<TAB>expected_branch: run corpus_gen again"
    HEADER_TABS="${#tabs}"
    return 0
  fi
  if [ -n "$EMPTY_FROM" ]; then
    while [ "$EMPTY_FROM" -lt "$1" ]; do
      bad_row "$EMPTY_FROM"
      EMPTY_FROM=$((EMPTY_FROM + 1))
    done
    EMPTY_FROM=""
  fi
  # Every row has the header's eight columns. Ids become paths, so only the 231 corpus ids pass
  # (is_case_id), and a cell is taken exactly as written, so a space in an id or a class rejects
  # the row.
  ok=1
  [ "${#tabs}" -eq "$HEADER_TABS" ] || ok=0
  is_case_id "$id" || ok=0
  case "$class" in CP|IN|BOUNDARY|CR) ;; *) ok=0;; esac
  if [ "$ok" -eq 0 ]; then
    bad_row "$1"
    return 0
  fi
  case "$SEEN" in *" $id "*) fail "$MANIFEST lists case id $id more than once (line $1)";; esac
  SEEN="$SEEN$id "
  IDS+=("$id")
  CLASSES+=("$class")
  COUNT=$((COUNT + 1))
}
read_capped "$MANIFEST" "$MANIFEST_BUDGET" "$MANIFEST_LINE_BOUND" manifest_line "run corpus_gen again"
# An empty manifest has no line 1, so it fails the header check as an empty line 1 does.
[ -n "$HEADER_TABS" ] || manifest_line 1 ""
[ "$BAD_COUNT" -le "$BAD_SHOWN" ] || BAD="$BAD and $((BAD_COUNT - BAD_SHOWN)) more"
[ -z "$BAD" ] || fail "$MANIFEST has rows that are not <case id><TAB><class> with the header's $((HEADER_TABS + 1)) columns, at lines:$BAD"
[ "$COUNT" -gt 0 ] || fail "$MANIFEST lists no case"
echo "cases: $COUNT (corpus_gen writes 231)"
# Each case folder must be a folder, its input.txt a regular file, and its transcript.txt absent
# or a regular file, none of them a symbolic link (path_kind). Every case is checked: the ids
# with no input.txt and the paths of the wrong kind are each listed in one FAIL.
MISSING=""
WRONG=""
for id in "${IDS[@]}"; do
  path_kind "$C/$id"
  case "$KIND" in
    folder) ;;
    absent) MISSING="$MISSING $id"; continue;;
    *) WRONG="$WRONG $id"; continue;;
  esac
  path_kind "$C/$id/input.txt"
  case "$KIND" in
    file) ;;
    absent) MISSING="$MISSING $id";;
    *) WRONG="$WRONG $id/input.txt";;
  esac
  path_kind "$C/$id/transcript.txt"
  case "$KIND" in
    absent|file) ;;
    *) WRONG="$WRONG $id/transcript.txt";;
  esac
done
[ -z "$WRONG" ] || fail "in $C, each of these is a symbolic link or not of its kind (a case folder must be a folder, input.txt and transcript.txt regular files), and none is read or written through:$WRONG. Remove each, then run cargo run --offline --locked --bin corpus_gen, which writes the case folders and input.txt files again"
[ -z "$MISSING" ] || fail "input.txt missing for:$MISSING (run cargo run --offline --locked --bin corpus_gen)"
# The run files and the scratch exports must each be absent or a regular file, and run1/ and
# run2/ absent or folders, none of them a symbolic link.
for run_file in "$C/run-summary.txt" "$C/meta.txt" "$C/SHA256SUMS" \
  "$W/export-before.zwr" "$W/export-before.err" "$W/export-after.zwr" "$W/export-after.err"; do
  require_output "$run_file"
done
require_folder "$W/run1" ""
require_folder "$W/run2" ""
# Each inspect writes to a file, and its exit status is checked before the file is read, so a
# failed or stopped inspect never passes its output on; the file must hold exactly one line.
run_bounded "$DEADLINE_INSPECT" "docker image inspect $CORPUS_SNAP" \
  docker image inspect --format '{{.Id}}' "$CORPUS_SNAP" > "$P/snapshot-id.out" 2> "$P/snapshot-id.err"
RC=$?
check_deadline
[ "$RC" -eq 0 ] \
  || fail "image $CORPUS_SNAP not found or not readable (docker image inspect exited with status $RC; see $P/snapshot-id.err): run tests/golden/ifcap/corpus/scripts/load_corpus.sh first"
read_one_line "$P/snapshot-id.out" \
  || fail "docker image inspect did not print the id of $CORPUS_SNAP as one line of at most 4095 characters; see $P/snapshot-id.out"
SNAP_ID="$LINE"
[ -n "$SNAP_ID" ] || fail "image $CORPUS_SNAP not found: run tests/golden/ifcap/corpus/scripts/load_corpus.sh first"
[ "$SNAP_ID" = "$BASE_SNAP_ID" ] || fail "the id of $CORPUS_SNAP ($SNAP_ID) differs from $BASE snapshot_id ($BASE_SNAP_ID): run load_corpus.sh again"
run_bounded "$DEADLINE_INSPECT" "docker image inspect $BASE_IMAGE" \
  docker image inspect --format '{{index .RepoDigests 0}}' "$BASE_IMAGE" > "$P/base-digest.out" 2> "$P/base-digest.err"
RC=$?
check_deadline
[ "$RC" -eq 0 ] \
  || fail "cannot read the digest of $BASE_IMAGE (docker image inspect exited with status $RC; see $P/base-digest.err): pull it with docker pull $BASE_IMAGE"
read_one_line "$P/base-digest.out" \
  || fail "docker image inspect did not print the digest of $BASE_IMAGE as one line of at most 4095 characters; see $P/base-digest.out"
DIGEST="$LINE"
[ -n "$DIGEST" ] || fail "cannot read the digest of $BASE_IMAGE: pull it with docker pull $BASE_IMAGE"
# The snapshot ids say which container named NAME step 2 may replace (container_preflight):
# SNAP_ID, checked above, and the id of vehu-snap:gc-base, which need not exist here.
optional_image_id "$GC_SNAP" gc-base-id
GC_ID="$IMAGE_ID"
echo "container:       $NAME"
echo "snapshot:        $CORPUS_SNAP ($SNAP_ID)"
echo "base image:      $BASE_IMAGE ($DIGEST)"
echo "source revision: $SOURCE_REVISION"
container_preflight "$SNAP_ID" "$GC_ID"
# container_preflight leaves FOUND_ID at the container named NAME that it accepted, or empty.
PREFLIGHT_ID="$FOUND_ID"

step "2. Container for run 1"
# free_name <id> <what>: before a restore, whose docker rm -f in restore_container, the text
# load_corpus.sh shares, removes whatever container NAME names, remove <what>, the container <id>
# this run identified, by that id when <id> is not empty, under the deadline of a container
# removal; then stop with a FAIL unless NAME names no container. So the only container this
# script removes is one it identified by its id: before run 1 the one container_preflight
# accepted, before run 2 its own (OWN_ID). A container found with NAME after that removal is not
# this run's: it is left as it is, and NAME is not replaced. A failed or stopped removal is fatal.
free_name() {
  local rc
  if [ -n "$1" ]; then
    run_bounded "$DEADLINE_CONTAINER" "the docker rm -f of $2 (container $NAME, id $1)" \
      docker rm -f "$1" >/dev/null 2> "$P/free-name.err"
    rc=$?
    check_deadline
    if [ "$rc" -ne 0 ]; then
      sed -n 1,10p "$P/free-name.err"
      fail "docker rm -f $1 exited with status $rc, so $2 (container $NAME) was not removed; see $P/free-name.err"
    fi
    echo "container $NAME: removed $2, id $1"
  fi
  container_lookup
  [ -z "$FOUND_ID" ] \
    || fail "container $NAME names $FOUND_ID, which this run did not identify as a container it may remove, so it is left as it is and $NAME is not replaced: if it is disposable, remove it by hand (docker rm -f $FOUND_ID), or set NAME to a name no container has"
}
free_name "$PREFLIGHT_ID" "the container that had the name before this run, started from $GC_SNAP or $CORPUS_SNAP"
run_bounded "$DEADLINE_CONTAINER" "the restore of container $NAME from $CORPUS_SNAP (docker rm -f, then docker run -d)" \
  restore_container "$CORPUS_SNAP" || { check_deadline; fail "docker run failed for $CORPUS_SNAP"; }
container_started "$SNAP_ID" "$CORPUS_SNAP"
probe_ready || fail "container not ready after 600s (shell-only readiness probe, SPEC.md O-16; check: docker logs $NAME)"
echo "container $NAME ready"
warm_up

step "3. Start command"
# detect_start_command <file>: vc_detect_inquiry on the container this run restored, by its id
# OWN_ID (the kit function uses its argument only as the docker exec target, and the command it
# detects names no container), then INQUIRY_CMD and INQUIRY_NOTE written to <file>, one per line,
# because run_bounded runs it in a subshell whose variables do not come back. Its status is that
# of the write: the kit function's last command is an assignment, so its own status means nothing.
detect_start_command() {
  vc_detect_inquiry "$OWN_ID"
  printf '%s\n' "$INQUIRY_CMD" "$INQUIRY_NOTE" > "$1"
}
rm -f "$P/start-command.txt" || fail "cannot remove $P/start-command.txt"
run_bounded "$DEADLINE_INSPECT" "the start-command detection (vc_detect_inquiry on container $NAME, id $OWN_ID)" \
  detect_start_command "$P/start-command.txt"
RC=$?
check_deadline
[ "$RC" -eq 0 ] || fail "cannot write the detected start command to $P/start-command.txt (status $RC)"
# IFS= and -r keep both values byte for byte: the note can end in a space, and the command holds
# quotes, backslashes and $.
INQUIRY_CMD=""
INQUIRY_NOTE=""
{ IFS= read -r INQUIRY_CMD && IFS= read -r INQUIRY_NOTE; } 2>/dev/null < "$P/start-command.txt" \
  || fail "cannot read the detected start command back from $P/start-command.txt"
if [ -n "$INQUIRY_NOTE" ]; then
  echo "note: $INQUIRY_NOTE"
  fail "the start command would not be the README's (tests/golden/ifcap/README.md Part B step 1), so nothing is recorded"
fi
echo "start command: $INQUIRY_CMD"

step "4. Export before"
# A plain mkdir after the removal, so that run1/ and run2/ are this run's own new folders. Every
# file this run records is written first in P: in P/corpus those for the corpus folder, under the
# same relative names, in P/run1 and P/run2 those for W/run1 and W/run2, and the exports in P
# itself. None has another name until step 11 publishes them all.
rm -rf "$W/run1" "$W/run2" || fail "cannot clear $W/run1 and $W/run2"
mkdir "$W/run1" "$W/run2" || fail "cannot create $W/run1 and $W/run2"
mkdir "$P/corpus" "$P/run1" "$P/run2" || fail "cannot create $P/corpus, $P/run1 and $P/run2"
rm -f "$P/diffs.tsv" || fail "cannot remove $P/diffs.tsv"
: > "$P/diffs.tsv" || fail "cannot write $P/diffs.tsv"
# Each export of the evidence pair is written by export_own, from the restored container
# addressed by its id, to new files in P and checked there; its hash and step 6's comparison read
# it there, and step 11 publishes it under its name in W. fresh_output clears that name now, so
# that no earlier run's export stands there while this run records, and step 11 clears it again.
fresh_output "$W/export-before.zwr"
fresh_output "$W/export-before.err"
run_bounded "$DEADLINE_BULK" "the scope export before run 1" export_own "$P/export-before.zwr" "$P/export-before.err"
RC=$?
check_deadline
check_export export-before "$RC"
BEFORE_SHA="$(shasum -a 256 "$P/export-before.zwr" | cut -d' ' -f1)"
[ -n "$BEFORE_SHA" ] || fail "shasum -a 256 failed on $P/export-before.zwr"
[ "$BEFORE_SHA" = "$BASE_EXPORT_SHA" ] \
  || fail "the export before (sha256 $BEFORE_SHA) differs from $BASE export_sha256 ($BASE_EXPORT_SHA): the container does not hold the loaded corpus state"
echo "export before: $P/export-before.zwr (sha256 $BEFORE_SHA, equal to $BASE), which step 11 publishes as $W/export-before.zwr"
# The run files of an earlier run go first, and step 5 removes each case's earlier transcript
# before its session: a run that stops before step 11 publishes SHA256SUMS leaves no listing in
# C, so the corpus reader and check_corpus.sh accept no recording there.
rm -f "$C/meta.txt" "$C/run-summary.txt" "$C/SHA256SUMS" || fail "cannot remove the run files of an earlier run in $C"


step "5. Run 1 ($COUNT cases)"
# No pseudo-terminal (no -t), so the transcript holds exactly what the original wrote. Each case's
# input, transcript and standard error are opened first, on descriptors 3, 4 and 5, each checked,
# so a file that cannot be opened stops the run instead of passing for an exit status of the
# original. The session is then inquiry_session, which attaches the three, run by run_bounded under
# DEADLINE_SESSION, with check_deadline straight after. A case's exit status is evidence only:
# whatever it is, a docker exec status of 124 included, the transcript is kept as written. A
# session still running at its deadline is incomplete evidence, not an exit status: it is not
# retried, and the run stops with a FAIL that names the docker rm -f of the container to run by
# hand, since the session can run on in the container after its docker exec is stopped.
# The transcript and the standard error are new files in P, the transcript in P/corpus/<id>, a
# folder made for that case alone, so neither open meets an entry put there by anyone else, and
# each keeps that one name until step 11 publishes it, into C and W/run1; status.tsv, written in
# P/run1, likewise. The case's transcript from an earlier run is still removed from C just before
# its session (fresh_output), as step 4 removed the earlier run files, so that C never holds an
# earlier run's transcript of a case this run has reached; step 11 checks and clears the name
# again before it publishes this run's.
# The sessions address the container by NAME, as meta.txt's start_command records them, so NAME is
# checked to name OWN_ID just before the first session and again just after each one. When NAME no
# longer names OWN_ID, that session may have run on another container, and the run stops with a
# FAIL, as it does when a session runs out of its deadline, before anything this run recorded is
# published or any run file is written (NO_RUN_FILES).
NO_RUN_FILES=". Nothing this run recorded is published, and $C holds no run file, so neither check_corpus.sh nor the corpus reader accepts a recording there"
# DEADLINE_SESSION: the wall-clock limit, in seconds, of each inquiry session of run 1 and run 2:
# 300 s, the limit of a container restore. A session feeds one case's few input lines to one
# inquiry and ends within seconds, so the limit leaves ample room for a slow or emulated host while
# a session stalled in the daemon, the transport or the container cannot hold up the run files.
DEADLINE_SESSION=300
# inquiry_session: one inquiry session, the start command exactly as meta.txt's start_command
# records it, docker exec -i NAME su - vehu -c INQUIRY_CMD, with no pseudo-terminal (no -t). The
# caller opens the case's input, transcript and standard error on descriptors 3, 4 and 5 and checks
# each; this attaches them, so it runs inside the operation run_bounded supervises, whose subshell
# would otherwise give the session /dev/null, and the docker exec keeps no other copy of the three.
# Its status is the docker exec's. Used by run 1 and run 2 alike.
inquiry_session() {
  docker exec -i "$NAME" su - vehu -c "$INQUIRY_CMD" <&3 >&4 2>&5 3<&- 4>&- 5>&-
}
: > "$P/run1/status.tsv" || fail "cannot write $P/run1/status.tsv"
n=0
RC1=()
require_own_container "run the run 1 sessions, which address it by name"
for id in "${IDS[@]}"; do
  n=$((n + 1))
  # The earlier run's transcript, checked again and removed before the session, since the cases
  # before it take a while.
  fresh_output "$C/$id/transcript.txt"
  mkdir "$P/corpus/$id" || fail "cannot create $P/corpus/$id"
  exec 3< "$C/$id/input.txt" || fail "cannot read $C/$id/input.txt"
  exec 4> "$P/corpus/$id/transcript.txt" || fail "cannot write $P/corpus/$id/transcript.txt"
  exec 5> "$P/run1/$id.stderr" || fail "cannot write $P/run1/$id.stderr"
  run_bounded "$DEADLINE_SESSION" "the run 1 session of $id (case $n of $COUNT, docker exec -i $NAME, container id $OWN_ID)" \
    inquiry_session
  rc=$?
  [ -z "$BOUNDED_EXPIRED" ] \
    || BOUNDED_EXPIRED="$BOUNDED_EXPIRED. The session can run on in container $NAME after its docker exec ends: remove that container by hand (docker rm -f $OWN_ID)$NO_RUN_FILES"
  check_deadline
  exec 3<&- 4>&- 5>&-
  RC1+=("$rc")
  printf '%s\t%s\n' "$id" "$rc" >> "$P/run1/status.tsv" || fail "cannot write $P/run1/status.tsv"
  echo "run 1: $n of $COUNT $id exit $rc"
  require_own_container "keep the run 1 transcript of $id as evidence, since its session may have run on that other container" "$NO_RUN_FILES"
done

step "6. Export after"
# As in step 4: its name in W cleared, written in P, checked and compared there, and published in
# W by step 11.
fresh_output "$W/export-after.zwr"
fresh_output "$W/export-after.err"
run_bounded "$DEADLINE_BULK" "the scope export after run 1" export_own "$P/export-after.zwr" "$P/export-after.err"
RC=$?
check_deadline
check_export export-after "$RC"
# cmp exits 0 for equal files and 1 for different ones, the only difference collected; any other
# status is a failed comparison (a file it could not read), which is fatal.
cmp -s "$P/export-before.zwr" "$P/export-after.zwr"
cmp_rc=$?
case "$cmp_rc" in
  0)
    EXPORTS=IDENTICAL
    echo "export after equals export before: the inquiries changed no data"
    ;;
  1)
    EXPORTS=DIFFERENT
    printf 'DIFF\t%s\n' export >> "$P/diffs.tsv" || fail "cannot write $P/diffs.tsv"
    echo "export after DIFFERS from export before. First lines of the difference:"
    diff "$P/export-before.zwr" "$P/export-after.zwr" | sed -n 1,20p
    ;;
  *) fail "cmp could not compare $P/export-before.zwr with $P/export-after.zwr (status $cmp_rc)";;
esac
echo "exports=$EXPORTS"

step "7. Run 2 on a fresh container"
# Run 1's container is removed by its id, never through NAME, before the restore (free_name).
free_name "$OWN_ID" "the run 1 container"
run_bounded "$DEADLINE_CONTAINER" "the restore of container $NAME from $CORPUS_SNAP (docker rm -f, then docker run -d)" \
  restore_container "$CORPUS_SNAP" || { check_deadline; fail "docker run failed for $CORPUS_SNAP"; }
container_started "$SNAP_ID" "$CORPUS_SNAP"
probe_ready || fail "container not ready after 600s (shell-only readiness probe, SPEC.md O-16; check: docker logs $NAME)"
echo "container $NAME ready; start command as in step 3"
warm_up
# As in step 5, each case's transcript and standard error are new files in P, the transcript in
# P/run2/<id>, each session is inquiry_session under DEADLINE_SESSION, with check_deadline
# straight after, and NAME is checked to name OWN_ID just before the first session and again just
# after each one. Step 11 publishes the files, status.tsv included, into W/run2, making each
# W/run2/<id> folder then. The run-1 and run-2 transcripts are compared through their names in
# P, while neither has another name.
: > "$P/run2/status.tsv" || fail "cannot write $P/run2/status.tsv"
n=0
RC2=()
require_own_container "run the run 2 sessions, which address it by name"
for id in "${IDS[@]}"; do
  n=$((n + 1))
  mkdir "$P/run2/$id" || fail "cannot create $P/run2/$id"
  exec 3< "$C/$id/input.txt" || fail "cannot read $C/$id/input.txt"
  exec 4> "$P/run2/$id/transcript.txt" || fail "cannot write $P/run2/$id/transcript.txt"
  exec 5> "$P/run2/$id.stderr" || fail "cannot write $P/run2/$id.stderr"
  run_bounded "$DEADLINE_SESSION" "the run 2 session of $id (case $n of $COUNT, docker exec -i $NAME, container id $OWN_ID)" \
    inquiry_session
  rc=$?
  [ -z "$BOUNDED_EXPIRED" ] \
    || BOUNDED_EXPIRED="$BOUNDED_EXPIRED. The session can run on in container $NAME after its docker exec ends: remove that container by hand (docker rm -f $OWN_ID)$NO_RUN_FILES"
  check_deadline
  exec 3<&- 4>&- 5>&-
  RC2+=("$rc")
  printf '%s\t%s\n' "$id" "$rc" >> "$P/run2/status.tsv" || fail "cannot write $P/run2/status.tsv"
  echo "run 2: $n of $COUNT $id exit $rc"
  require_own_container "keep the run 2 transcript of $id or compare it with run 1, since its session may have run on that other container" "$NO_RUN_FILES"
done
RUNS=IDENTICAL
for id in "${IDS[@]}"; do
  # As in step 6: status 1 is a collected difference, any status above 1 a fatal failed comparison.
  cmp -s "$P/corpus/$id/transcript.txt" "$P/run2/$id/transcript.txt"
  cmp_rc=$?
  case "$cmp_rc" in
    0) ;;
    1)
      RUNS=DIFFERENT
      printf 'DIFF\t%s\n' "$id" >> "$P/diffs.tsv" || fail "cannot write $P/diffs.tsv"
      echo "$id: run 1 and run 2 DIFFER. First lines of the difference:"
      diff "$P/corpus/$id/transcript.txt" "$P/run2/$id/transcript.txt" | sed -n 1,20p
      ;;
    *) fail "cmp could not compare $P/corpus/$id/transcript.txt with $P/run2/$id/transcript.txt (status $cmp_rc)";;
  esac
done
echo "runs=$RUNS"

step "8. Paging detector"
# Two rules quarantine a case, each by counting a literal prompt in the case's run-1 transcript,
# read through its name in P (see below). The counts are literal: they show how often a prompt
# was printed, not why. Rule 1, for classes IN, CP and CR: a is the count of every HALT_PROMPT and
# b the count of every END_PROMPT. The shorter prompt is a substring of the longer one, so a
# complete unpaged order contributes 2 to a and 1 to b, and the case is quarantined when a > 2b.
# BOUNDARY cases are exempt from rule 1 only: CE-25 answers the first pause with ^ and never
# reaches the second. Rule 2, for every class, BOUNDARY included: the case is quarantined when
# PAUSE_PROMPT, FileMan's list pause prompt, occurs at least once. A case either rule finds, or
# both, is quarantined and counted once. A quarantine classifies, and never fails, the run.
HALT_PROMPT="ENTER '^' TO HALT: "
END_PROMPT="END OF DISPLAY--PRESS RETURN OR ENTER '^' TO HALT: "
PAUSE_PROMPT="Type <Enter> to continue or '^' to exit: "
# count_prompt <literal> <file>: set PROMPTS to the number of times <literal> occurs in <file>.
# grep exits 1 when nothing matches, a valid count of 0. A grep that cannot read the file, a count
# that cannot be written or read back, or one that is not a number, is fatal.
count_prompt() {
  LC_ALL=C grep -a -o -F "$1" "$2" | wc -l > "$P/paging.count"
  PIPE_ST=("${PIPESTATUS[@]}")
  [ "${PIPE_ST[1]}" -eq 0 ] || fail "cannot count the prompts of $2 into $P/paging.count"
  [ "${PIPE_ST[0]}" -le 1 ] || fail "grep could not read $2 (status ${PIPE_ST[0]})"
  read -r PROMPTS < "$P/paging.count" || fail "cannot read $P/paging.count"
  case "$PROMPTS" in ''|*[!0123456789]*) fail "$P/paging.count holds no count for $2: $PROMPTS";; esac
}
# The rules read each transcript through its name in P, the only name it has until step 11
# publishes it: a regular file, not a FIFO or a symbolic link, that this run created in a folder
# it made for that case alone inside P, the folder of mode 0700 that mktemp -d made for this run.
# So no copy is made, the reads run with no deadline of their own, and the bytes counted are
# those run 2 was compared with and step 11 hashes, publishes and checks against that digest.
# Each must still be a regular file, not a symbolic link, of at most PAGING_BUDGET bytes,
# measured before it is counted, as read_capped measures, by wc -c with the path, which begins
# with /, as an argument. Any other stops the run with a FAIL naming it. The transcripts are only
# read. An empty one passes here, since step 12 and the corpus reader report it.
PAGING_BUDGET=1048576  # 1 MiB, the transcript.txt budget of src/golden.rs that step 1 cites
QUARANTINED_IDS=" "
QUARANTINED=0
i=0
while [ "$i" -lt "$COUNT" ]; do
  id="${IDS[$i]}"
  class="${CLASSES[$i]}"
  i=$((i + 1))
  f="$P/corpus/$id/transcript.txt"
  path_kind "$f"
  [ "$KIND" = file ] || fail "paging detector: $f, the run-1 transcript of $id, is not a regular file ($KIND)"
  bytes="$(LC_ALL=C wc -c "$f")" || fail "paging detector: cannot take the size of $f"
  bytes="${bytes#"${bytes%%[! ]*}"}"
  bytes="${bytes%%[!0123456789]*}"
  [ -n "$bytes" ] || fail "paging detector: wc -c gave no byte count for $f"
  [ "$bytes" -le "$PAGING_BUDGET" ] \
    || fail "paging detector: $f holds $bytes bytes, more than the $PAGING_BUDGET bytes the corpus reader allows a transcript"
  case "$class" in
    IN|CP|CR)
      count_prompt "$HALT_PROMPT" "$f"
      a="$PROMPTS"
      count_prompt "$END_PROMPT" "$f"
      b="$PROMPTS"
      if [ "$a" -gt "$((2 * b))" ]; then
        QUARANTINED_IDS="$QUARANTINED_IDS$id "
        QUARANTINED=$((QUARANTINED + 1))
        echo "QUARANTINED: $id ($a pauses for $b end-of-display prompts)"
      fi
      ;;
  esac
  count_prompt "$PAUSE_PROMPT" "$f"
  if [ "$PROMPTS" -gt 0 ]; then
    case "$QUARANTINED_IDS" in
      *" $id "*) ;;
      *)
        QUARANTINED_IDS="$QUARANTINED_IDS$id "
        QUARANTINED=$((QUARANTINED + 1));;
    esac
    echo "QUARANTINED: $id (list pause prompt)"
  fi
done
echo "quarantined: $QUARANTINED of $COUNT"


step "9. run-summary.txt"
# The format src/golden.rs reads: the three identity lines, one tab-separated case line per case in
# manifest order (id, status, run 1 exit status, run 2 exit status; the statuses are evidence for
# people, and the reader reads only the first two fields), then one DIFF line per difference.
# Each run file is written as a new file in P/corpus, which step 11 hashes and then publishes.
{
  printf 'exports=%s\n' "$EXPORTS"
  printf 'export_sha256=%s\n' "$BEFORE_SHA"
  printf 'runs=%s\n' "$RUNS"
  i=0
  while [ "$i" -lt "$COUNT" ]; do
    id="${IDS[$i]}"
    case "$QUARANTINED_IDS" in *" $id "*) status=QUARANTINED;; *) status=RECORDED;; esac
    printf '%s\t%s\t%s\t%s\n' "$id" "$status" "${RC1[$i]}" "${RC2[$i]}"
    i=$((i + 1))
  done
  cat "$P/diffs.tsv"
} > "$P/corpus/run-summary.txt" || fail "cannot write $P/corpus/run-summary.txt"
echo "wrote $P/corpus/run-summary.txt, which step 11 publishes as $C/run-summary.txt"

step "10. meta.txt"
# The keys of golden::CORPUS_META_KEYS, each once and in that order. The context is the constant
# SPEC.md O-01 answer, because a recording run may run no M context probe. The start command is the one
# every case ran, with the resolved container name. Written in P/corpus, as in step 9.
{
  printf 'image_digest=%s\n' "$DIGEST"
  printf 'snapshot_id=%s\n' "$SNAP_ID"
  printf 'source_revision=%s\n' "$SOURCE_REVISION"
  printf '%s\n' 'context={"DUZ":".5","IOF":"#","IOSL":"60","STATION":"500"}'
  printf 'start_command=docker exec -i %s su - vehu -c "%s"\n' "$NAME" "$INQUIRY_CMD"
} > "$P/corpus/meta.txt" || fail "cannot write $P/corpus/meta.txt"
echo "wrote $P/corpus/meta.txt, which step 11 publishes as $C/meta.txt"

step "11. SHA256SUMS"
# Until here nothing this run recorded has a name outside P, so the comparisons of steps 6 and 7,
# the paging detector of step 8 and the digests below read bytes that no other name can change.
# The digests cover every file the run binds: BASE.txt, meta.txt, run-summary.txt and each case's
# input.txt and transcript.txt, as paths relative to the corpus folder, sorted bytewise. Text mode
# gives <64 lower-case hex digits><two spaces><path>, the form the corpus reader accepts.
# BASE.txt and the inputs, which this run only reads, are hashed in C. meta.txt, run-summary.txt
# and the transcripts are hashed in P/corpus, where this run wrote them under the same relative
# names, so each digest is of the bytes this run wrote, the bytes run 2 was compared with and
# step 8 counted. The two passes are merged by path, field 3 of a line split at each space (no
# path holds one), and the merged paths must be the sorted list, line for line. P/sums.digests,
# a copy of the result, is never published, so nothing written through a published name reaches
# it. P/sums.staged holds its lines for the COUNT+2 files this run publishes in C: here and in
# step 12 each of them is checked against it (verify_sums).
# Then the publication: each file this run recorded is given its name in W or C (publish), that
# name first checked again and cleared (fresh_output), since the runs take a while: the exports
# and the files of run1/ and run2/ in W, each W/run2/<id> folder made here, then the transcripts,
# run-summary.txt and meta.txt in C. Each of those COUNT+2 names in C must then still be its
# staged file, and that file, read through its name in P/corpus, must hold the bytes of its
# digest; only then is SHA256SUMS published, last. A run that stops before that leaves no
# SHA256SUMS in C, so neither check_corpus.sh nor the corpus reader accepts a recording there.
{
  printf '%s\n' BASE.txt meta.txt run-summary.txt
  for id in "${IDS[@]}"; do
    printf '%s\n' "$id/input.txt" "$id/transcript.txt"
  done
} > "$P/sums.list" || fail "cannot write $P/sums.list"
LC_ALL=C sort "$P/sums.list" > "$P/sums.sorted" || fail "cannot sort $P/sums.list"
rm -f "$P/SHA256SUMS.new" || fail "cannot remove $P/SHA256SUMS.new"
# These loops walk IDS, not standard input, and run no docker command.
(
  cd "$C" || exit 1
  files=(BASE.txt)
  for id in "${IDS[@]}"; do files+=("$id/input.txt"); done
  shasum -a 256 "${files[@]}" > "$P/sums.read"
) || fail "shasum -a 256 failed in $C"
(
  cd "$P/corpus" || exit 1
  files=(meta.txt run-summary.txt)
  for id in "${IDS[@]}"; do files+=("$id/transcript.txt"); done
  shasum -a 256 "${files[@]}" > "$P/sums.written"
) || fail "shasum -a 256 failed in $P/corpus"
LC_ALL=C sort -t ' ' -k 3,3 "$P/sums.read" "$P/sums.written" > "$P/SHA256SUMS.new" \
  || fail "cannot merge $P/sums.read and $P/sums.written into $P/SHA256SUMS.new"
LISTED="$(wc -l < "$P/sums.sorted")" || fail "cannot count the lines of $P/sums.sorted"
LISTED="${LISTED// /}"
SUMS="$(wc -l < "$P/SHA256SUMS.new")" || fail "cannot count the lines of $P/SHA256SUMS.new"
SUMS="${SUMS// /}"
case "$LISTED" in ''|*[!0123456789]*) fail "wc -l gave no line count for $P/sums.sorted: $LISTED";; esac
case "$SUMS" in ''|*[!0123456789]*) fail "wc -l gave no line count for $P/SHA256SUMS.new: $SUMS";; esac
[ "$SUMS" = "$LISTED" ] || fail "$P/SHA256SUMS.new has $SUMS lines for $LISTED files"
BAD_SUMS="$(LC_ALL=C grep -cvE '^[0-9a-f]{64}  [A-Za-z0-9._/-]+$' "$P/SHA256SUMS.new")"
[ "$BAD_SUMS" = "0" ] || fail "$P/SHA256SUMS.new has $BAD_SUMS lines that are not <sha256><two spaces><path>"
LC_ALL=C cut -c 67- "$P/SHA256SUMS.new" > "$P/sums.paths" || fail "cannot take the paths of $P/SHA256SUMS.new"
cmp -s "$P/sums.paths" "$P/sums.sorted" \
  || fail "$P/SHA256SUMS.new does not list exactly the paths of $P/sums.sorted, in that order (cmp status $?)"
cp "$P/SHA256SUMS.new" "$P/sums.digests" || fail "cannot copy $P/SHA256SUMS.new to $P/sums.digests"
cmp -s "$P/SHA256SUMS.new" "$P/sums.digests" \
  || fail "$P/sums.digests is not a copy of $P/SHA256SUMS.new (cmp status $?)"
# P/sums.staged: the lines of P/sums.digests, in their order, for the files this run wrote in
# P/corpus and publishes in C: meta.txt, run-summary.txt and every transcript. BASE.txt and the
# inputs, which this run only reads and never publishes, are left out. It must have COUNT+2
# lines. P/sums.ok is what shasum -a 256 -c prints when each of them holds the bytes of its
# digest: "<path>: OK" for each path of P/sums.staged, in that order.
STAGED=$((COUNT + 2))
LC_ALL=C grep -E '^[0-9a-f]{64}  (meta\.txt|run-summary\.txt|[^/]+/transcript\.txt)$' "$P/sums.digests" > "$P/sums.staged"
staged_rc=$?
[ "$staged_rc" -le 1 ] || fail "cannot take the lines of the staged files from $P/sums.digests into $P/sums.staged (grep status $staged_rc)"
STAGED_SUMS="$(wc -l < "$P/sums.staged")" || fail "cannot count the lines of $P/sums.staged"
STAGED_SUMS="${STAGED_SUMS// /}"
case "$STAGED_SUMS" in ''|*[!0123456789]*) fail "wc -l gave no line count for $P/sums.staged: $STAGED_SUMS";; esac
[ "$STAGED_SUMS" = "$STAGED" ] \
  || fail "$P/sums.staged has $STAGED_SUMS lines for the $STAGED files this run publishes in $C ($COUNT transcripts, meta.txt and run-summary.txt)"
LC_ALL=C cut -c 67- "$P/sums.staged" > "$P/sums.staged.paths" || fail "cannot take the paths of $P/sums.staged"
LC_ALL=C sed 's/$/: OK/' "$P/sums.staged.paths" > "$P/sums.ok" || fail "cannot write $P/sums.ok"
# verify_sums <note>: check the COUNT+2 files this run published in C against P/sums.staged,
# never opening a published name. Each name, in the order of P/sums.staged, must first be a
# regular file, not a symbolic link (path_kind, as publish checks it), and the very file staged
# under the same relative name in P/corpus ([ -ef ], which compares what stat gives and opens
# neither): else a FAIL names it. shasum -a 256 -c, run in P/corpus, then reads each file through
# that private name, the inode the published name was just shown to be, so a change written in
# place through the published name is a change to the bytes it reads, while an entry put at the
# published name since, a FIFO or a symbolic link, can neither hold the read up nor send it
# outside the corpus. It must exit 0 and print exactly P/sums.ok. Otherwise the lines other than
# OK are shown, and the run stops with a FAIL naming the first file shasum did not report OK, or,
# when it reported none, its status. Each FAIL ends with <note>.
verify_sums() {
  local rc first path n=0
  while IFS= read -r path; do
    path_kind "$C/$path"
    [ "$KIND" = file ] && [ "$C/$path" -ef "$P/corpus/$path" ] \
      || fail "$C/$path is no longer the file this run wrote as $P/corpus/$path and published under that name (found: $KIND): it was removed or replaced since$1"
    n=$((n + 1))
  done < "$P/sums.staged.paths" || fail "cannot read $P/sums.staged.paths$1"
  [ "$n" -eq "$STAGED" ] || fail "$P/sums.staged.paths names $n of the $STAGED files this run published in $C$1"
  (cd "$P/corpus" && LC_ALL=C shasum -a 256 -c "$P/sums.staged") > "$P/sums.check" 2> "$P/sums.check.err"
  rc=$?
  [ "$rc" -eq 0 ] && cmp -s "$P/sums.check" "$P/sums.ok" && return 0
  LC_ALL=C grep -v ': OK$' "$P/sums.check" | sed -n 1,10p
  first="$(LC_ALL=C grep -v ': OK$' "$P/sums.check" | sed -n 1p)"
  [ -z "$first" ] \
    || fail "$C/${first%: *}, the file this run wrote as $P/corpus/${first%: *}, does not hold the bytes whose digest $P/sums.staged lists (shasum -a 256 -c in $P/corpus: ${first##*: }, status $rc; see $P/sums.check and $P/sums.check.err)$1"
  fail "shasum -a 256 -c in $P/corpus exited with status $rc and did not report each of the $STAGED files of $P/sums.staged OK; see $P/sums.check and $P/sums.check.err$1"
}
for f in export-before.zwr export-before.err export-after.zwr export-after.err run1/status.tsv run2/status.tsv; do
  fresh_output "$W/$f"
  publish "$P/$f" "$W/$f"
done
for id in "${IDS[@]}"; do
  fresh_output "$W/run1/$id.stderr"
  publish "$P/run1/$id.stderr" "$W/run1/$id.stderr"
  mkdir "$W/run2/$id" || fail "cannot create $W/run2/$id"
  fresh_output "$W/run2/$id/transcript.txt"
  publish "$P/run2/$id/transcript.txt" "$W/run2/$id/transcript.txt"
  fresh_output "$W/run2/$id.stderr"
  publish "$P/run2/$id.stderr" "$W/run2/$id.stderr"
done
echo "published in $W: export-before.zwr, export-after.zwr, their .err files, run1/ and run2/"
for id in "${IDS[@]}"; do
  fresh_output "$C/$id/transcript.txt"
  publish "$P/corpus/$id/transcript.txt" "$C/$id/transcript.txt"
done
for f in run-summary.txt meta.txt; do
  fresh_output "$C/$f"
  publish "$P/corpus/$f" "$C/$f"
done
echo "published in $C: $COUNT transcripts, run-summary.txt and meta.txt"
verify_sums ". SHA256SUMS is not published, so neither check_corpus.sh nor the corpus reader accepts a recording in $C: record again"
echo "checked: each of the $STAGED files this run published in $C is still the file it wrote and holds, read through its name in $P/corpus, the bytes of its digest"
fresh_output "$C/SHA256SUMS"
publish "$P/SHA256SUMS.new" "$C/SHA256SUMS"
echo "wrote $C/SHA256SUMS ($SUMS files)"

step "12. Result"
# The container step 7 started is removed by its id OWN_ID, never through NAME, so no name check
# comes first: a container that has taken NAME since is not this run's and is left alone. A
# removal that fails is fatal, as every failed docker command is, but the recording files are
# complete by now and stay as written: the container, and the scratch folder P a FAIL keeps, are
# the only things left behind. The empty-transcript count reads the transcripts in P. Removing P
# removes only its names: each file published from it stays under its name in C or W.
: > "$P/final-remove.err" \
  || fail "cannot write $P/final-remove.err, so container $NAME (id $OWN_ID) was not removed: remove it by hand (docker rm -f $OWN_ID). The recording files in $C (transcripts, run-summary.txt, meta.txt, SHA256SUMS) are already written and kept."
if ! run_bounded "$DEADLINE_CONTAINER" "docker rm -f $OWN_ID (container $NAME)" docker rm -f "$OWN_ID" >/dev/null 2> "$P/final-remove.err"; then
  sed -n 1,10p "$P/final-remove.err"
  [ -z "$BOUNDED_EXPIRED" ] \
    || fail "$BOUNDED_EXPIRED, so container $NAME (id $OWN_ID) may remain: remove it by hand (docker rm -f $OWN_ID). The recording files in $C (transcripts, run-summary.txt, meta.txt, SHA256SUMS) are already written and kept."
  fail "docker rm -f $OWN_ID failed, so container $NAME (id $OWN_ID) remains: remove it by hand (docker rm -f $OWN_ID). The recording files in $C (transcripts, run-summary.txt, meta.txt, SHA256SUMS) are already written and kept."
fi
NONZERO=0
for rc in "${RC1[@]}"; do
  [ "$rc" -eq 0 ] || NONZERO=$((NONZERO + 1))
done
EMPTY=""
for id in "${IDS[@]}"; do
  [ -s "$P/corpus/$id/transcript.txt" ] || EMPTY="$EMPTY $id"
done
echo "exports=$EXPORTS"
echo "runs=$RUNS"
echo "quarantined: $QUARANTINED of $COUNT"
echo "run 1 cases with a non-zero exit status (evidence only): $NONZERO"
[ -z "$EMPTY" ] || echo "empty transcripts, which check_corpus.sh and the corpus reader reject:$EMPTY"
if [ -s "$P/diffs.tsv" ]; then
  echo "differences:"
  cat "$P/diffs.tsv"
fi
# Before P is removed, each name this run published in C and W must still be, as a regular file
# and not a symbolic link, the very file it wrote in P. A hard link shares its bytes with its
# stage, so a change written in place through a published name changes the stage too and keeps
# that identity: SHA256SUMS, read through its stage P/SHA256SUMS.new, which the loop below shows
# the published name still to be, must therefore also still equal P/sums.digests, the copy that
# step 11 never published, and each file published in C must still be its stage and match those
# digests, read through its stage (verify_sums). No check opens a published name, so an entry put
# at one after the loop, a FIFO or a symbolic link, can neither hold a read up nor send it outside
# the corpus. A file in W, which neither check_corpus.sh nor the corpus reader reads, is checked
# by identity alone. A corpus file put in place of one, or changed, fails check_corpus.sh and the
# corpus reader as well; here it stops the run with a FAIL naming it.
i=0
while [ "$i" -lt "${#PUBLISHED_PATHS[@]}" ]; do
  path_kind "${PUBLISHED_PATHS[$i]}"
  [ "$KIND" = file ] && [ "${PUBLISHED_PATHS[$i]}" -ef "${PUBLISHED_STAGES[$i]}" ] \
    || fail "${PUBLISHED_PATHS[$i]} is no longer the file this run wrote as ${PUBLISHED_STAGES[$i]} and published under that name: it was removed or replaced since. SHA256SUMS lists the digests of the files this run wrote, so check_corpus.sh and the corpus reader reject a corpus file put in place of one; ${PUBLISHED_STAGES[$i]} keeps what this run wrote"
  i=$((i + 1))
done
cmp -s "$P/SHA256SUMS.new" "$P/sums.digests" \
  || fail "$C/SHA256SUMS, the file this run wrote as $P/SHA256SUMS.new and published under that name, no longer holds the digests this run took, which $P/sums.digests keeps (cmp status $?): it was written to since step 11 published it, or cannot be read, so it no longer binds the bytes this run compared, classified and hashed; record again"
verify_sums ". It changed since step 11 checked it, and check_corpus.sh and the corpus reader, which check the same digests, reject it; record again"
rm -rf "$P" \
  || fail "cannot remove the private scratch folder $P: remove that folder by hand. The recording files in $C (transcripts, run-summary.txt, meta.txt, SHA256SUMS) are already written and kept."
echo
if [ "$EXPORTS" = IDENTICAL ] && [ "$RUNS" = IDENTICAL ]; then
  echo "RESULT: RECORDED $COUNT CASES. Next: tests/golden/ifcap/corpus/scripts/check_corpus.sh, then cargo test --offline --locked"
  exit 0
fi
echo "RESULT: DIFFERENCES FOUND"
exit 1
