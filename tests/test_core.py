from nebula.core.permutation import PermutationEngine
from nebula.core.sites import SiteManager
import os

def test_permutation_engine():
    username = "johndoe"
    perms = PermutationEngine.generate(username)
    assert "johndoe" in perms
    assert "john_doe" in perms
    assert "john.doe" in perms

def test_site_manager():
    # Write a temporary site list for testing
    test_sites_file = "data/test_sites.json"
    sites = [
        {"name": "TestSite", "url": "http://example.com/{}", "error_type": "status_code", "category": "test"}
    ]
    import json
    with open(test_sites_file, 'w') as f:
        json.dump(sites, f)
    
    sm = SiteManager(test_sites_file)
    assert len(sm.get_sites()) == 1
    assert sm.get_sites()[0]["name"] == "TestSite"
    
    os.remove(test_sites_file)

if __name__ == "__main__":
    test_permutation_engine()
    test_site_manager()
    print("Tests passed!")
