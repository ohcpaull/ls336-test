from frappy.client import SecopClient
import time

c = SecopClient('localhost:10767')
c.connect()

#for i in range(10):
#    print(c.getParameter('T', 'value'))
#    time.sleep(10)
c.setParameter('T', 'target', 310)


