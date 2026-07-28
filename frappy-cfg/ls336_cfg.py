from os import environ

# either change the uri or set the environment variable 'LS_URI'
lakeshore_uri = environ.get('LS_URI', 'tcp://10.157.205.163:7777')
# TEST_CHANGE_123
Node('ls336.platypus.acns',  # a globally unique identification
     'this is an example cryostat for the Frappy tutorial',  # describes the node
      interface='tcp://10767')  # you might choose any port number > 1024
IO('io', lakeshore_uri)  # the communicator (its class will be detected automatically)
Mod('T',
    'frappy_acns.lakeshore.TemperatureLoop',
    'Sample Temperature',
    io='io',
    channel='A',  # the channel on the LakeShore for this module
    loop=1,  # the loop to be used
    value=Param(max=470),  # set the maximum expected T
    target=Param(max=420),  # set the maximum allowed target T
    heater_range=3,  # 5 for model 350
    )
print("Loading Heater Modules:")
Mod('Heater',
    'frappy_acns.lakeshore.Heater',
    'Heater Output',
    io='io',
    output=1,
    value=Param(max=100),
    #visibility='expert',
    )
