from scapy.all import ARP, Ether, srp, conf

conf.iface = "Wi-Fi"


def scan_network(network):

    arp_request = ARP(
        pdst=network
    )

    broadcast = Ether(
        dst="ff:ff:ff:ff:ff:ff"
    )

    packet = broadcast / arp_request


    answered = srp(
        packet,
        timeout=2,
        verbose=False
    )[0]


    devices = []


    for sent, received in answered:

        devices.append({
            "ip": received.psrc,
            "mac": received.hwsrc
        })


    return devices


if __name__ == "__main__":

    devices = scan_network("192.168.100.0/24")

    for device in devices:
        print(device)