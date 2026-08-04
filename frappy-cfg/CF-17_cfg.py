from os import environ

# either change the uri or set the environment variable 'LS_URI'
lakeshore_uri = environ.get('LS_URI', 'tcp://10.157.205.161:7777')

Node('ls336.platypus.acns',  # a globally unique identification
     'this is an example cryostat for the Frappy tutorial',  # describes the node
      interface='tcp://10767')  # you might choose any port number > 1024
IO('io', lakeshore_uri)  # the communicator (its class will be detected automatically)
IO('TPG_io', 'tcp://10.157.205.99:4001')

Mod('T_HEx',
    'frappy_acns.lakeshore.TemperatureLoop',
    'Heat Exchanger Temperature',
    io='io',
    channel='A',  # the channel on the LakeShore for this module
    loop=1,  # the loop to be used
    value=Param(max=330),  # set the maximum expected T
    target=Param(max=325),  # set the maximum allowed target T
    heater_range=3,  #TODO: Check if heater range should change
    )
Mod('T_cold_probe',
    'frappy_acns.lakeshore.TemperatureLoop',
    'Sample Temperature for a cold stick',
    io='io',
    channel='B',  # the channel on the LakeShore for this module
    loop=2,  # the loop to be used
    value=Param(),  # set the maximum expected T
    target=Param(max=325),  # set the maximum allowed target T
    heater_range=3,  # 5 for model 350
    )

Mod('T_hot_probe',
    'frappy_acns.lakeshore.TemperatureLoop',
    'Sample Temperature for a hot stick',
    io='io',
    channel='C',  # the channel on the LakeShore for this module
    loop=1,  # the loop to be used
    value=Param(max=800),  # set the maximum expected T
    target=Param(max=750),  # set the maximum allowed target T
    heater_range=3,  # 5 for model 350
    )
Mod('T_cold_head',
    'frappy_acns.lakeshore.TemperatureSensor',
    'Temperature of the Cold Head',
    io='io',
    channel='D',  # the channel on the LakeShore for this module
    value=Param(max=470),  # set the maximum expected T
    )
Mod('Heater_HEx',
    'frappy_acns.lakeshore.Heater',
    'Heater Output for the Heat Exchanger',
    io='io',
    output=1,
    value=Param(max=100),
    #visibility='expert',
    )
Mod('Heater_cold_probe',
    'frappy_acns.lakeshore.Heater',
    'Heater output for the cold stick',
    io='io',
    output=2,
    value=Param(max=100)
    )
Mod('pressure',
    'frappy_acns.pfeiffer.PfeifferTPGPressureSensor',
    'Pressure sensor for the Pfeiffer TPG vacuum gauge',
    io='TPG_io',
    channel=1,
    )
