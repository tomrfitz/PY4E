name = input("Enter file:")
if len(name) < 1:
    name = "mbox-short.txt"
handle = open(name)

count = 0
addresses = []
for line in handle:
    if line.startswith("From "):
        address = line.split(" ")[1]
        addresses.append(address)
        count += 1

addr_set = set(addresses)
senders = []
counts = []
for sender in addr_set:
    senders.append(sender)
    count_sender = len([sender for adr in addresses if sender == adr])
    counts.append(count_sender)

senders_counts_dict = {sender: count for (sender, count) in zip(senders, counts)}


print(max(senders, key=senders_counts_dict.get), max(senders_counts_dict.values()))  # type: ignore
