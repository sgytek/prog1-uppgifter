"""Shared helper for the tests: runs a student's program the way it looks in a terminal.

check50 does not show what a test types, so a failed check shows the program's
question and answer glued together ("What's your name? Hello Ada") and the input
never appears. Run sends one input at a time and records a transcript with each
input where it was typed, like in a real terminal:

    What's your name? Ada
    Hello Ada

On failure the transcript, the inputs and the command go into the failure payload,
and ci/kor_tester.py shows them to the student. Use it in a test like this:

    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from _terminal import Run

    Run("python3 hello.py", ["Ada"]).expect_output(r"Hello, Ada!\\s*$", "Hello, Ada!").expect_exit(0)

Messages for students are in Swedish.
"""

import re
import shlex

import check50
import pexpect

FIRST_WAIT = 2.0  # seconds to wait for the program to start and print its first question
NEXT_WAIT = 1.0   # seconds to wait for the next question
QUIET = 0.15      # the program counts as waiting for input after this long without output


def english_or_swedish(english, swedish):
    """Runs the check english. If it fails, runs swedish, the same check as it was before
    all input and output became English (2026-12-08), and passes if that passes.
    Otherwise the student sees why the English check failed."""
    try:
        english()
    except check50.Failure as failure:
        try:
            swedish()
        except check50.Failure:
            raise failure


class Run:
    def __init__(self, command, inputs=(), timeout=3):
        self.command = command
        self.inputs = list(inputs)
        self.output = ""      # only what the program printed, used for matching
        self.transcript = ""  # what a terminal would show, inputs included
        self.exitcode = None
        self.process = pexpect.spawn("bash -c " + shlex.quote(command),
                                     encoding="utf-8", echo=False, timeout=timeout)
        try:
            for i, line in enumerate(self.inputs):
                self._read_until_quiet(FIRST_WAIT if i == 0 else NEXT_WAIT)
                if not self.process.isalive():
                    break
                self.process.sendline(line)
                self.transcript += line + "\n"
            self.finished = self._wait_for_end(timeout)
        except UnicodeDecodeError:
            self.stop()
            raise self.failure("programmet skrev ut något som inte är giltig text")

    def _add(self, text):
        text = text.replace("\r\n", "\n")
        # Tracebacks name the test's temporary folder, e.g. /tmp/tmpab12/check/age.py.
        text = re.sub(r'File "[^"\n]*/([^/"\n]+\.py)"', r'File "\1"', text)
        self.output += text
        self.transcript += text

    @property
    def crashed(self):
        return self.finished and self.exitcode != 0 and "Traceback (most recent call last)" in self.output

    def _read_until_quiet(self, wait):
        """Reads what the program prints until it has been quiet for a moment."""
        timeout = wait
        while True:
            try:
                self._add(self.process.read_nonblocking(4096, timeout=timeout))
            except (pexpect.TIMEOUT, pexpect.EOF):
                return
            timeout = QUIET

    def _wait_for_end(self, timeout):
        """Waits for the program to end. Returns False if it is still running."""
        try:
            self.process.expect(pexpect.EOF, timeout=timeout)
        except pexpect.TIMEOUT:
            self._add(self.process.before)
            return False
        self._add(self.process.before)
        self.process.close()
        self.exitcode = self.process.exitstatus
        return True

    def stop(self):
        if self.process.isalive():
            self.process.terminate(force=True)

    def _payload(self, failure):
        failure.payload.update({"command": self.command, "input": self.inputs, "run": self.transcript})
        return failure

    def mismatch(self, expected, help=None):
        """A failure that shows the expected output next to the run."""
        self.stop()
        return self._payload(check50.Mismatch(expected, self.output, help=help))

    def failure(self, message, help=None):
        """A failure that shows a message next to the run."""
        self.stop()
        return self._payload(check50.Failure(message, help=help))

    def expect_output(self, pattern, expected, regex=True, help=None, swedish=None):
        """Fails unless the output contains pattern. expected is what the student is shown.

        swedish is the output the task asked for before all output became English
        (2026-12-08). It is accepted too, so solutions that already passed still pass.
        """
        patterns = [pattern] + ([swedish] if swedish else [])
        found = any(re.search(p, self.output) if regex else p in self.output for p in patterns)
        if not found:
            raise self.mismatch(expected, help=help)
        return self

    def expect_exit(self, code):
        """Fails unless the program has ended with the exit code code."""
        if not self.finished:
            raise self.failure("programmet avslutades inte. Väntar det kanske på mer inmatning?")
        if self.exitcode != code:
            raise self.failure(f"programmet skulle avslutas med kod {code}, men avslutades med kod {self.exitcode}")
        return self

    def expect_waiting(self, help=None):
        """Fails unless the program is still running, i.e. asks again after the inputs."""
        if self.crashed:
            raise self.failure("programmet kraschade, men det skulle ha frågat igen", help=help)
        if self.finished:
            raise self.failure("programmet godtog svaret, men det skulle ha frågat igen", help=help)
        self.stop()
        return self
