line = "Turn every badge into a passport stamp: a dated city-style seal, a streak visa that expires if you skip, and a shareable passport page friends can stamp back."
print(line, end="")
import os; os.makedirs('/output', exist_ok=True); open('/output/entry.txt','w').write(line)
