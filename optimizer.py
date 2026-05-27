class Optimizer:

    # ---------------- CONSTANT FOLDING ----------------
    def constant_folding(self, tac):
        result = []

        for line in tac:
            parts = line.split()

            if len(parts) == 5:
                left, op, right = parts[2], parts[3], parts[4]

                if left.isdigit() and right.isdigit():
                    val = eval(f"{left}{op}{right}")
                    result.append(f"{parts[0]} = {val}")
                else:
                    result.append(line)
            else:
                result.append(line)

        return result

    # ---------------- CONSTANT PROPAGATION ----------------
    def constant_propagation(self, tac):
        values = {}
        result = []

        for line in tac:
            parts = line.split()

            if len(parts) == 3 and parts[2].isdigit():
                values[parts[0]] = parts[2]
                result.append(line)
            else:
                new_parts = []
                for part in parts:
                    if part in values:
                        new_parts.append(values[part])
                    else:
                        new_parts.append(part)
                result.append(" ".join(new_parts))

        return result

    # ---------------- DEAD CODE ELIMINATION ----------------
    def dead_code_elimination(self, tac):
        used = set()

        for line in tac:
            parts = line.split()
            if len(parts) > 2:
                used.update(parts[2:])

        result = []
        for line in tac:
            var = line.split()[0]
            if var in used or "=" not in line:
                result.append(line)

        return result

    # ---------------- MAIN OPTIMIZE ----------------
    def optimize(self, tac):
        tac = self.constant_folding(tac)
        tac = self.constant_propagation(tac)
        tac = self.constant_folding(tac)  # run again after propagation
        tac = self.dead_code_elimination(tac)
        return tac