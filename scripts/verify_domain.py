def verify_domain(domain: str):
    print(f"Checking SPF/DKIM for {domain} (mock)")

if __name__ == "__main__":
    verify_domain("example.com")
