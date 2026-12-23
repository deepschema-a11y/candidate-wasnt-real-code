"""advisory.py - tactics from advisories that have no matching control."""
def uncovered(tactics, controls):
    """controls: {name: set of tactics it addresses}"""
    covered = set().union(*controls.values()) if controls else set()
    return sorted(set(tactics) - covered)

if __name__ == "__main__":
    print(uncovered({"rented account", "kvm hardware", "face swap"},
                    {"live check": {"face swap"}, "usb inventory": {"kvm hardware"}}))
