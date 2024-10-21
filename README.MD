# PASSOS:

## 1. Instalar `pyNetLogo` : `pip install pyNetLogo`
## 2. Iniciar Netlogo env e dar load ao modelo:
```
import pynetlogo


# Initialize NetLogo connection
netlogo = pynetlogo.NetLogoLink(gui=True)

# Set up NetLogo
netlogo.command('setup')  # Ensure the setup procedure runs correctly in NetLogo

```

Pedro correr:  C:\Users\pedro\anaconda3\python.exe .\teste.py