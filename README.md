# Homebrewed encryption
I wrote this several years ago and I can't remember how exactly it works, all I know is that I fixed an issue that I called the "fingerprinting problem," where one password would cause unique signatures in every block.
This was done by hashing the bytes of the previous key for every round to make a naive key derivation function.
# DO NOT USE THIS IN PRODUCTION!!!
