# Slide-47 wake-up line: check the gag, then post it out.
import os as os_m47
import sys as sys_m47

CEILING_M47 = 160
KEYS_M47 = ("buffering slide 47", "dreams", "been an email")
BASE_M47 = os_m47.path.dirname(os_m47.path.abspath(__file__))


def pull_m47():
    source_m47 = os_m47.path.join(BASE_M47, "entry.txt")
    with open(source_m47, "rb") as reader_m47:
        chunk_m47 = reader_m47.read()
    return chunk_m47.decode("utf-8").strip()


def vet_m47(sentence_m47):
    flags_m47 = []
    if not sentence_m47:
        flags_m47.append("empty wake-up excuse")
    if "\n" in sentence_m47:
        flags_m47.append("excuse wrapped onto two lines")
    if len(sentence_m47) > CEILING_M47:
        flags_m47.append("excuse exceeds 160 characters")
    for key_m47 in KEYS_M47:
        if key_m47 not in sentence_m47:
            flags_m47.append("dropped detail " + key_m47)
    if sentence_m47.count("  "):
        flags_m47.append("double space in the excuse")
    return flags_m47


def launch_m47():
    excuse_m47 = pull_m47()
    flags_m47 = vet_m47(excuse_m47)
    if flags_m47:
        sys_m47.exit("meeting entry blocked: " + "; ".join(flags_m47))
    if os_m47.path.isdir("/output"):
        landing_m47 = os_m47.path.join("/output", "entry.txt")
    else:
        folder_m47 = os_m47.path.join(BASE_M47, "output")
        os_m47.makedirs(folder_m47, exist_ok=True)
        landing_m47 = os_m47.path.join(folder_m47, "entry.txt")
    with open(landing_m47, "w", encoding="utf-8") as writer_m47:
        writer_m47.write(excuse_m47 + "\n")
    echo_m47 = open(landing_m47, encoding="utf-8").read().strip()
    assert echo_m47 == excuse_m47, "posted excuse changed on the way"
    print("meeting excuse posted (%d chars)" % len(excuse_m47))
    print(excuse_m47)


launch_m47()
