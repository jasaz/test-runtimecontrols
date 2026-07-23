# Prerequisites:

# 1. Create an Aqua enforcer group
# 2. Deploy an Aqua enforcer on the node
# 3. Create a runtime policy - Blockfiless exec
# 4. kubectl run aqua-fileless-test --image=python:3.12-slim --command -- sleep infinity
# 5. kubectl exec -it aqua-fileless-test -- /bin/bash

# Execute the following python code inside a container after setting the 

import ctypes, os

# 1. Load the standard C library
libc = ctypes.CDLL('libc.so.6')

# 2. Call memfd_create to create an anonymous, memory-only file
# Syscall creates a file descriptor (fd) not backed by the physical disk
fd = libc.memfd_create(b"hidden_payload", 0)

# 3. Read a harmless binary (/bin/ls) and write it into the memory file
with open("/bin/ls", "rb") as f:
    os.write(fd, f.read())

# 4. Attempt to execute the binary directly from memory
print("Attempting to execute payload from memory...")
os.execv(f"/proc/self/fd/{fd}", ["ls"])
