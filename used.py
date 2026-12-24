import struct
f = open("fs.img", "rb")
f.seek(1024)                      # superblock
sb = struct.unpack("<8I", f.read(32))
f.seek(sb[7] * 1024)              # bitmap
bits = f.read(sb[1] // 8)
print("used blocks:", sum(bin(b).count("1") for b in bits))