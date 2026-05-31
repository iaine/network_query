import socket
from concurrent.futures import ThreadPoolExecutor, as_completed

INPUT_FILE = ""
OUTPUT_FILE = ""
MAX_WORKERS = 20  # Tune this based on your system/network

def resolve_domain(domain):
    results = []
    try:
        # getaddrinfo returns all resolved addresses
        infos = socket.getaddrinfo(domain, None)

        seen_ips = set()
        for info in infos:
            ip = info[4][0]
            if ip not in seen_ips:
                seen_ips.add(ip)
                results.append((domain, ip))

    except socket.gaierror:
        print(f"Could not resolve {domain}")

    return results


def main():
    with open(INPUT_FILE, "r") as infile:
        domains = [line.strip() for line in infile if line.strip()]

    with open(OUTPUT_FILE, "a") as outfile:
        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
            futures = {executor.submit(resolve_domain, d): d for d in domains}

            for future in as_completed(futures):
                domain = futures[future]
                print(domain)

                try:
                    results = future.result()
                    for d, ip in results:
                        outfile.write(f"{d} {ip}\n")
                except Exception as e:
                    print(f"Error processing {domain}: {e}")


if __name__ == "__main__":
    main()
