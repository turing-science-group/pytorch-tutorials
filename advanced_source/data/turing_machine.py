
import random

class MultiTapeTuringGenerator:
    """ 4-Tape Generative Turing Machine M = (Q, Sigma, Gamma, delta, q_0, q_halt)
    producing INPUT / REASONING / OUTPUT execution traces. """

    def __init__(self, digits=(1, 2, 3)):
        self.digits = digits

    def run_machine(self, instructions: list[tuple], verbose: bool = False) -> str:
        """ Executes a sequence of operations on a 4-tape Turing machine:
        - Tape 1 (t1): INPUT stream (write-only)
        - Tape 2 (work): Read/write unary register ['>', 'I', ..., '_']
        - Tape 3 (t3): REASONING stream (write-only)
        - Tape 4 (t4): OUTPUT stream (write-only) """
        # q_0 -> q_disp: Initialize all 4 tapes
        t1 = list("INPUT: ")
        work = [">", "_"]
        head = 1  # Tape 2 head starts on the first blank cell after '>'
        t3 = list("REASONING: ")
        t4 = list("OUTPUT: ")

        first_reason = True
        first_output = True

        def move_work(direction: str):
            nonlocal head
            if direction == "R":
                head += 1
                if head >= len(work):
                    work.append("_")
            elif direction == "L":
                head = max(0, head - 1)

        def snap_work() -> str:
            return "".join(work).rstrip("_") + "_"

        if verbose:
            print(f"[q_0] Work Tape: {snap_work()} (head={head})")

        for op_type, arg in instructions:
            if op_type == "SET":
                # State q_set(d): sweep left erasing existing tally I -> _
                move_work("L")
                while work[head] == "I":
                    work[head] = "_"
                    move_work("L")
                # Now at '>'; move right and write d tallies
                move_work("R")
                for _ in range(arg):
                    work[head] = "I"
                    move_work("R")

                t1.extend(list(f"x = {arg}; "))
                prefix = "" if first_reason else "; "
                t3.extend(list(f"{prefix}x={arg}"))
                first_reason = False

            elif op_type == "ADD":
                # State q_add(d): head is already at first '_' past tally; write d tallies
                for _ in range(arg):
                    work[head] = "I"
                    move_work("R")

                # Sweep left to '>' to count updated unary tally
                move_work("L")
                count = 0
                while work[head] == "I":
                    count += 1
                    move_work("L")
                # Return head to first '_' past tally
                move_work("R")
                while work[head] == "I":
                    move_work("R")

                t1.extend(list(f"x = x + {arg}; "))
                prefix = "" if first_reason else "; "
                t3.extend(list(f"{prefix}x={count}"))
                first_reason = False

            elif op_type == "PRINT":
                # State q_prt: non-destructively sweep left to '>' to read tally
                move_work("L")
                count = 0
                while work[head] == "I":
                    count += 1
                    move_work("L")
                # Return head to first '_' past tally
                move_work("R")
                while work[head] == "I":
                    move_work("R")

                t1.extend(list("print(x); "))
                r_prefix = "" if first_reason else "; "
                t3.extend(list(f"{r_prefix}print({count})"))
                first_reason = False

                o_prefix = "" if first_output else "; "
                t4.extend(list(f"{o_prefix}{count}"))
                first_output = False

            if verbose:
                op_label = f"{op_type}({arg})" if arg is not None else op_type
                print(f"[{op_label:<8}] Work Tape: {snap_work():<12} | T3: {''.join(t3)}")

        # State q_halt: concatenate output tapes
        return f"{''.join(t1)}{''.join(t3)} {''.join(t4)}"

    def sample_program(self, min_steps=3, max_steps=6) -> list[tuple]:
        """Samples a valid instruction schedule for the machine."""
        num_steps = random.randint(min_steps, max_steps)
        prog = []
        has_printed = False

        for step in range(num_steps):
            if step == 0:
                prog.append(("SET", random.choice(self.digits)))
            elif step == num_steps - 1 and not has_printed:
                prog.append(("PRINT", None))
                has_printed = True
            else:
                choice = random.choice(["SET", "ADD", "ADD", "PRINT"])
                if choice == "PRINT":
                    prog.append(("PRINT", None))
                    has_printed = True
                else:
                    prog.append((choice, random.choice(self.digits)))
        return prog

    def generate_dataset(self, n_samples=5000, min_steps=3, max_steps=6, seed=42) -> list[str]:
        """Generates n_samples unique INPUT / REASONING / OUTPUT traces."""
        random.seed(seed)
        traces = set()
        while len(traces) < n_samples:
            prog = self.sample_program(min_steps=min_steps, max_steps=max_steps)
            traces.add(self.run_machine(prog))
        return list(traces)

# --- Execute Simulation ---
tm = MultiTapeTuringGenerator(digits=(1, 2, 3))

print("=== Sample 4-Tape Turing Machine Execution ===")
sample_trace = tm.run_machine([("SET", 2), ("ADD", 3), ("PRINT", None)], verbose=True)
print(f"\nFinal Tape Output:\n{sample_trace}\n")

dataset = tm.generate_dataset(n_samples=5000, min_steps=3, max_steps=6)
print(f"Generated {len(dataset)} unique traces. First 8 examples:\n")
for row in dataset[:8]:
    print(row)
