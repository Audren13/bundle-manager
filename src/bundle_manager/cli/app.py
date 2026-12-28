import argparse
def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog='bundle-manager')
    p.parse_args(argv)
    return 0
