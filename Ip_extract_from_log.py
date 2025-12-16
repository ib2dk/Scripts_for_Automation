import json

unique_ip = set()

with open("C:/Users/hp/Documents/python_scripts/zeek_conn_logs.json", "r") as f:
    for ip in f:
        log = json.loads(ip.strip())
        src_ip = log.get("id.orig_h")
        dst_ip = log.get("id.resp_h")
        
        if src_ip:
            unique_ip.add(("SRC", src_ip))
        if dst_ip:
            unique_ip.add(("DST", dst_ip))

with open("output_file", "w") as file:          
    for label, ip in sorted(unique_ip):
        file.write(f"{label}: {ip}\n")
        
print(f"[+] saved {len(unique_ip)} unique IPs to output_file") 

with open("output_file", "r") as file:
    print(file.read())