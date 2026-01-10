"""Username permutation engine for fuzzy searching."""

from typing import Set


class PermutationEngine:
    """Generates variations of a username for fuzzy searching."""

    @staticmethod
    def generate(username: str, max_permutations: int = 50) -> list[str]:
        """Generate a list of username permutations.

        Args:
            username: Original username to generate variations from.
            max_permutations: Maximum number of permutations to return.

        Returns:
            List of unique username variations.
        """
        if not username:
            return []

        permutations: Set[str] = {username}

        # Basic transformations
        permutations.add(username.lower())
        permutations.add(username.upper())
        permutations.add(username.capitalize())

        # Remove and replace spaces
        permutations.add(username.replace(" ", ""))
        permutations.add(username.replace(" ", "_"))
        permutations.add(username.replace(" ", "."))
        permutations.add(username.replace(" ", "-"))

        # Replace common separators
        for sep_from, sep_to in [("_", "."), (".", "_"), ("-", "_"), ("_", "-")]:
            if sep_from in username:
                permutations.add(username.replace(sep_from, sep_to))

        # Add common suffixes/prefixes (only if username is reasonable length)
        if 3 <= len(username) <= 15:
            # Common number suffixes
            for num in ["1", "123", "12", "01", "001"]:
                permutations.add(f"{username}{num}")
                permutations.add(f"{username}_{num}")

            # Underscore variations
            permutations.add(f"_{username}")
            permutations.add(f"{username}_")
            permutations.add(f"_{username}_")

        # Split username if no separators exist
        if (
            "_" not in username
            and "." not in username
            and "-" not in username
            and len(username) > 4
        ):
            # Try splitting at different points
            for i in range(
                max(1, len(username) // 3),
                min(len(username), (2 * len(username) // 3) + 1),
            ):
                permutations.add(f"{username[:i]}_{username[i:]}")
                permutations.add(f"{username[:i]}.{username[i:]}")
                permutations.add(f"{username[:i]}-{username[i:]}")

        # Remove special characters (keep alphanumeric only)
        alphanumeric = "".join(c for c in username if c.isalnum())
        if alphanumeric and alphanumeric != username:
            permutations.add(alphanumeric)
            permutations.add(alphanumeric.lower())

        # Convert to sorted list and limit size
        result = sorted(permutations)
        return result[:max_permutations]

    @staticmethod
    def is_valid_username(
        username: str, min_length: int = 1, max_length: int = 50
    ) -> bool:
        """Check if a username is valid.

        Args:
            username: Username to validate.
            min_length: Minimum allowed length.
            max_length: Maximum allowed length.

        Returns:
            True if username is valid, False otherwise.
        """
        if not username:
            return False

        if len(username) < min_length or len(username) > max_length:
            return False

        # Check if username contains at least one alphanumeric character
        return any(c.isalnum() for c in username)
