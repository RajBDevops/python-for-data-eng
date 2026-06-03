import sys

pmr=int(sys.argv[1])
cmr=int(sys.argv[2])

units=cmr-pmr

Bill=units * 7

print(f'previous reading = {pmr} \n current reading={cmr} \nunits={units} \nBill to pay={Bill}')

