from typing import List, Set

class PermutationEngine:
    """Generates variations of a username for fuzzy searching."""

    @staticmethod
    def generate(username: str) -> List[str]:
        """Generates a list of username permutations."""
        permutations: Set[str] = {username}
        
        # Basic transformations
        permutations.add(username.lower())
        permutations.add(username.replace(" ", "_"))
        permutations.add(username.replace(" ", "."))
        permutations.add(username.replace(" ", ""))
        
        # Adding common separators if they don't exist
        if "_" not in username and "." not in username and len(username) > 3:
            # Try splitting at different points (from len//3 to 2*len//3)
            for i in range(max(1, len(username) // 3), min(len(username), (2 * len(username) // 3) + 1)):
                permutations.add(f"{username[:i]}_{username[i:]}")
                permutations.add(f"{username[:i]}.{username[i:]}")

        # Adding prefix/suffix variations (optional, can be expanded)
        # e.g. johndoe -> _johndoe, johndoe_
        # permutations.add(f"_{username}")
        # permutations.add(f"{username}_")
        
        return list(permutations)
