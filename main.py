from resolver import resolve_domain


domain=input("Enter domain: ")

result=resolve_domain(domain)

if result:
    print()

    print("Domain:",domain)
    print("IP:",result["ip"])
    print("Lookup:",result["time"],"ms")

else:
    print("Invalid domain")