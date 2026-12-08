# Gunicorn баптаулары (gunicorn app:app командасы бұл файлды автоматты түрде оқиды)
import os

# Тапсырмалар жедел жадта сақталатындықтан, бір worker процесі қолданылады:
# бірнеше worker болса, әр процесте өз тізімі болып, деректер сәйкессіз болады.
workers = 1
threads = 2
bind = "0.0.0.0:" + os.environ.get("PORT", "10000")
accesslog = "-"
errorlog = "-"
loglevel = "info"
