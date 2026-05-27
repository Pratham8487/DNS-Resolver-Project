import dns.resolver
import time


def resolve_domain(domain):

    start=time.time()

    try:
        answer=dns.resolver.resolve(domain,'A')

        end=time.time()

        return {
            "ip":answer[0].to_text(),
            "time":round((end-start)*1000,2)
        }

    except:
        return None