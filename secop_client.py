from frappy.client import SecopClient
import time

c = SecopClient('localhost:10767')
c.connect()

#for i in range(10):
#    print(c.getParameter('T', 'value'))
#    time.sleep(10)
value = c.getParameter('T_cold_probe', 'status')
# c.setParameter('T_cold_probe', target', 310)
print(str(value.value[0]))
print(str(value.value[1]))
print(str(value.timestamp))
print(str(value.readerror))

