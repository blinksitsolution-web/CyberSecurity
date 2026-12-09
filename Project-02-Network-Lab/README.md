# Packet Tracer and Wireshark network lab

Portfolio project 02. Original course label: Maxim Nyansa Week 2, TCP/IP networking, 12–16 October 2026.

## Overview

On Friday 16 October 2026 I ran three labs in Cisco Packet Tracer, Wireshark, and command-line network utilities. The network is Adepa Logistics, a fictional training network. I built the addressing plan, an extended access list, and a small set of checks, and I captured traffic on my own interface only.

I have not stored the Packet Tracer file, the captures, or the command output in this folder, so I do not quote packet counts or command results.

## Objective

Build and check a small routed network, restrict the warehouse zone with an extended access list, diagnose injected faults, and read ARP, DNS, ICMP, TCP, and TLS on my own interface.

## Approach

I split the head-office block `192.168.50.0/24` into four `/26` subnets (mask `255.255.255.192`). Three zones are built. The fourth is reserved.

| Zone | Network | Gateway | Usable hosts | Broadcast |
| --- | --- | --- | --- | --- |
| Admin | `192.168.50.0/26` | R1 Gi0/0 `192.168.50.1` | `.1`–`.62` | `192.168.50.63` |
| Warehouse | `192.168.50.64/26` | R1 Gi0/1 `192.168.50.65` | `.65`–`.126` | `192.168.50.127` |
| Guest (reserved) | `192.168.50.128/26` | not used in this lab | `.129`–`.190` | `192.168.50.191` |
| Servers | `192.168.50.192/26` | R1 Gi0/2 `192.168.50.193` | `.193`–`.254` | `192.168.50.255` |

Static addresses in the plan: PC-WH1 `192.168.50.70`, PC-WH2 `192.168.50.71`, SRV-Web `192.168.50.200`. Each uses mask `255.255.255.192`. Warehouse PCs use gateway `192.168.50.65`. The server uses gateway `192.168.50.193`. DNS for those devices is `192.168.50.200`.

The Admin DHCP pool is named ADMIN. I excluded `192.168.50.1` through `192.168.50.10`. The pool is network `192.168.50.0` `255.255.255.192`, default router `192.168.50.1`, DNS server `192.168.50.200`, and it hands out addresses from `.11` upward. PC-Admin1 and PC-Admin2 take an address from that pool.

I completed the lab on my own machine. A later pair exercise swaps a faulty copy with a classmate. No classmate is named here.

Tools I used:

- Cisco Packet Tracer, for the router, switches, PCs, server, DHCP, DNS, HTTP, the access list, and Simulation mode.
- Wireshark, for a capture of my own traffic and for display filters, capture filters, and conversation statistics.
- Windows PowerShell and Linux command-line utilities for the local interface, ARP, routing, connection, and DNS tables, plus the lab’s read-only network health-check script.

## Key Findings

**Packet Tracer.** I built one router (R1) with three Gigabit Ethernet links, three 2960 switches (SW-Admin, SW-WH, SW-Srv), four PCs, and one server (SRV-Web). Straight-through copper links connect each switch to a router interface and the end devices to the switches. SRV-Web serves HTTP and a DNS A record for `www.adepa.test` pointing at `192.168.50.200`.

Checks I used on the finished network: `ping` and `tracert` between zones, a browser request to `http://www.adepa.test`, and on R1 `show ip route`, `show arp`, `show ip dhcp binding`, and `show ip interface brief`. On SW-WH, `show mac address-table`. In Simulation mode I stepped through DHCP (Discover, Offer, Request, Acknowledge), then DNS, the TCP handshake, and HTTP. I have not kept the command output.

**Access list.** I applied an extended ACL named `WH_IN` inbound on R1 GigabitEthernet0/1. The Warehouse subnet `192.168.50.64/26` (wildcard `0.0.0.63`) may send DNS (UDP 53) and HTTP (TCP 80) to `192.168.50.200`, and ICMP to the Servers subnet `192.168.50.192/26`. Other IP traffic from that interface is denied. The list is read top to bottom and the first match wins. `show access-lists` is the check. The expected tests are that the warehouse web page still loads and that a ping from a Warehouse PC into the Admin zone is blocked.

**Troubleshooting.** I saved a second Packet Tracer file, injected three faults from the lab menu, and swapped it. Diagnosis follows six steps: identify the symptom, establish the scope, test connectivity, isolate the cause, correct and verify, and document. Which faults were injected, and the log of tests, are not in this repository.

**Wireshark.** Captures stayed on my own interface. Protocols I examined:

- ARP: request to the broadcast MAC, reply unicast, compared with the local ARP table.
- DNS: name lookup, A and AAAA records, TTL, and UDP port 53.
- ICMP: echo requests, and type 11 Time Exceeded messages while running traceroute, with the TTL on the probes.
- TCP: the handshake flags on a training HTTP login to the class server.
- TLS: the Client Hello, including the server name, against encrypted application data.

Display filters select packets already captured (`arp`, `dns`, `icmp`, `icmp.type == 11`, `tcp.port == 8000`, `tls.handshake.type == 1`). A capture filter limits what is recorded. In Statistics → Conversations a flow is the five-tuple of source IP, destination IP, source port, destination port, and protocol, with packet and byte counts. That is the same idea as a NetFlow record. The guide’s router NetFlow commands are reference only. I do not treat them as output from Packet Tracer.

**Command-line utilities.** I read five local tables:

| Station | Table | Commands I used |
| --- | --- | --- |
| 1 | Interfaces | `ipconfig /all`, `Get-NetIPConfiguration`; Linux `ip -br addr` |
| 2 | MAC-to-IP (ARP / neighbour) | `arp -a`, `Get-NetNeighbor`; Linux `ip neigh show` |
| 3 | Routing | `route print -4`, `Get-NetRoute`; Linux `ip route` |
| 4 | Connections and listeners | `netstat -ano`, `Get-NetTCPConnection`; Linux `ss` |
| 5 | DNS cache and lookups | `ipconfig /displaydns`, `nslookup`, `Resolve-DnsName`; Linux `dig` |

The health-check script is read-only. It writes interface, ARP, route, DNS, listening-port, and reachability sections to a text file. I have not saved that report here.

## Recommendations

I would keep two checks in front of any later reader of this lab: the warehouse page still loads, and a ping from Warehouse into Admin is blocked. I would also keep the six-step fault log with the actual faults filled in. Those files are not in this folder yet.

## Challenges and Limitations

Without the Packet Tracer file, the capture, and the health-check report, I can describe the design and the checks I ran. I cannot show the output. I do not invent packet counts.

## Lessons Learned

This exercise helped me understand the difference between a plan and evidence. The `/26` plan, the DHCP exclusions, and `WH_IN` are the work. A screenshot of `show access-lists`, or a ping that fails into Admin, is what would let someone else rely on it.

A display filter and a capture filter are not the same tool. One chooses rows after the capture. The other decides what is recorded.

## Skills Demonstrated

Subnetting a `/24` into `/26` networks, static and DHCP addressing, default gateways, DNS and HTTP on a server, an extended ACL, and a six-step fault log. Reading DHCP, ARP, DNS, TCP, ICMP, and TLS in Packet Tracer Simulation mode and in Wireshark.

The lab cover assigns the session to EXIN Cyber & IT Security Foundation topics 1.1 (nodes, links, and TCP/IP addressing) and 1.2 (OSI and TCP/IP models, and the protocols above), plus troubleshooting and defence terms from the basic concept list. This lab is bootcamp practice. It is not an EXIN certificate.

## Project Files

This page is the lab record. No Packet Tracer file, capture, or command transcript is stored beside it.
