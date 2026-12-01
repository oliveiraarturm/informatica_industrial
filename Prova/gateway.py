import asyncio

from rtu import RTU
from tcp import TCP


async def main():

    tcp = TCP(port=1502)
    plc = RTU("COM2")

    await plc.connect()
    await tcp.start()



    while True:


        #######################################################
        # COLOQUE AQUI OS HOLDING REGISTERS DO SEU SUPERVISÓRIO
        #######################################################

        valueHR_0 = await plc.read_hr(0x4338)  
        

        ###########################################################
        # COLOQUE AQUI AS MEMÓRIAS, ENTRADAS E SAÍDAS DO SEU SUPERVISÓRIO M1,X1,Y1....
        ###########################################################

        valueX_0 = await plc.read_memory(0x0000)        

        valueY_0 = await plc.read_memory(0x0100)


        

        values = [
        valueHR_0, valueX_0, valueY_0
        ]

        if all(x is not None for x in values):
            

            #############################################
            # ESCREVER OS HOLDING REGISTERS NO MODBUS TCP  
            #############################################


            await tcp.write_hr(0, valueHR_0)

             

            #############################################
            # ESCREVER AS MEMÓRIAS NO MODBUS TCP  
            #############################################


            await tcp.write_memory(0, valueX_0) 
            await tcp.write_memory(10, valueY_0)   

  
        print(
             "valueX_0:", valueX_0,
             "valueY_0:", valueY_0,
             "valueHR_0:", valueHR_0,
            sep="\n"
        )
         
        await asyncio.sleep(.2)


asyncio.run(main())