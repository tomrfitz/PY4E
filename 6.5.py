text = "X-DSPAM-Confidence:    0.8475"

numslice = float(text[text.find(":") + 1 :].strip())
print(numslice)
