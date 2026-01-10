"""Unit tests for NebulaOSINT core modules."""

import json
import os
from pathlib import Path
from typing import Any

import pytest

from nebula.core.permutation import PermutationEngine
from nebula.core.sites import SiteManager


class TestPermutationEngine:
    """Tests for PermutationEngine class."""

    def test_basic_permutations(self) -> None:
        """Test basic username permutations."""
        username = "johndoe"
        perms = PermutationEngine.generate(username)

        assert "johndoe" in perms
        assert "john_doe" in perms
        assert "john.doe" in perms
        assert "john-doe" in perms
        assert len(perms) > 0

    def test_case_variations(self) -> None:
        """Test case variations in permutations."""
        username = "JohnDoe"
        perms = PermutationEngine.generate(username)

        assert "johndoe" in perms
        assert "JOHNDOE" in perms
        assert "Johndoe" in perms

    def test_space_handling(self) -> None:
        """Test space handling in usernames."""
        username = "john doe"
        perms = PermutationEngine.generate(username)

        assert "johndoe" in perms
        assert "john_doe" in perms
        assert "john.doe" in perms
        assert "john-doe" in perms

    def test_max_permutations(self) -> None:
        """Test that max_permutations limit is respected."""
        username = "testuser"
        max_perms = 10
        perms = PermutationEngine.generate(username, max_permutations=max_perms)

        assert len(perms) <= max_perms

    def test_empty_username(self) -> None:
        """Test empty username handling."""
        perms = PermutationEngine.generate("")
        assert len(perms) == 0

    def test_username_validation(self) -> None:
        """Test username validation."""
        assert PermutationEngine.is_valid_username("validuser") is True
        assert PermutationEngine.is_valid_username("valid_user") is True
        assert PermutationEngine.is_valid_username("") is False
        assert PermutationEngine.is_valid_username("a" * 100) is False

    def test_alphanumeric_extraction(self) -> None:
        """Test alphanumeric extraction from usernames."""
        username = "user@123!"
        perms = PermutationEngine.generate(username)

        assert "user123" in perms


class TestSiteManager:
    """Tests for SiteManager class."""

    @pytest.fixture
    def temp_sites_file(self, tmp_path: Path) -> Path:
        """Create a temporary sites file for testing."""
        sites_file = tmp_path / "test_sites.json"
        sites = [
            {
                "name": "TestSite1",
                "url": "https://example.com/{}",
                "error_type": "status_code",
                "error_code": 404,
                "category": "test",
            },
            {
                "name": "TestSite2",
                "url": "https://example2.com/users/{}",
                "error_type": "status_code",
                "error_code": 404,
                "category": "social",
            },
        ]

        with open(sites_file, "w", encoding="utf-8") as f:
            json.dump(sites, f)

        return sites_file

    def test_load_sites(self, temp_sites_file: Path) -> None:
        """Test loading sites from JSON file."""
        sm = SiteManager(str(temp_sites_file))

        assert len(sm.get_sites()) == 2
        assert sm.get_site_count() == 2

    def test_get_sites_by_category(self, temp_sites_file: Path) -> None:
        """Test filtering sites by category."""
        sm = SiteManager(str(temp_sites_file))

        social_sites = sm.get_sites(category="social")
        assert len(social_sites) == 1
        assert social_sites[0]["name"] == "TestSite2"

    def test_add_site(self, temp_sites_file: Path) -> None:
        """Test adding a new site."""
        sm = SiteManager(str(temp_sites_file))
        initial_count = sm.get_site_count()

        new_site = {
            "name": "NewSite",
            "url": "https://newsite.com/{}",
            "error_type": "status_code",
            "error_code": 404,
            "category": "new",
        }

        sm.add_site(new_site)
        assert sm.get_site_count() == initial_count + 1

    def test_get_categories(self, temp_sites_file: Path) -> None:
        """Test getting unique categories."""
        sm = SiteManager(str(temp_sites_file))

        categories = sm.get_categories()
        assert "test" in categories
        assert "social" in categories
        assert len(categories) == 2

    def test_get_category_stats(self, temp_sites_file: Path) -> None:
        """Test getting category statistics."""
        sm = SiteManager(str(temp_sites_file))

        stats = sm.get_category_stats()
        assert stats["test"] == 1
        assert stats["social"] == 1

    def test_missing_file(self, tmp_path: Path) -> None:
        """Test handling of missing sites file."""
        nonexistent_file = tmp_path / "nonexistent.json"
        sm = SiteManager(str(nonexistent_file))

        assert sm.get_site_count() == 0
        assert len(sm.get_sites()) == 0

    def test_invalid_json(self, tmp_path: Path) -> None:
        """Test handling of invalid JSON file."""
        invalid_file = tmp_path / "invalid.json"

        with open(invalid_file, "w") as f:
            f.write("{ invalid json }")

        sm = SiteManager(str(invalid_file))
        assert sm.get_site_count() == 0

    def test_save_sites(self, temp_sites_file: Path) -> None:
        """Test saving sites to file."""
        sm = SiteManager(str(temp_sites_file))

        new_site = {
            "name": "SavedSite",
            "url": "https://saved.com/{}",
            "error_type": "status_code",
            "error_code": 404,
            "category": "saved",
        }

        sm.add_site(new_site)
        result = sm.save_sites()

        assert result is True

        # Verify saved data
        sm2 = SiteManager(str(temp_sites_file))
        assert sm2.get_site_count() == 3


def test_integration_permutation_and_sites() -> None:
    """Integration test for permutation and site manager."""
    # Test that permutations work with real-world scenarios
    username = "test_user"
    perms = PermutationEngine.generate(username, max_permutations=20)

    assert len(perms) > 0
    assert username in perms

    # Verify all permutations are valid
    for perm in perms:
        assert isinstance(perm, str)
        assert len(perm) > 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
