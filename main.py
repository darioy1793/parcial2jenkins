from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.service import Service
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import time

service = Service("msedgedriver.exe")
driver = webdriver.Edge(service=service)
wait = WebDriverWait(driver, 10)

casos_prueba = [
    {
        "nombre": "Caso Positivo",
        "first": "Dario", "last": "Almachi", "email": "dario@gmail.com", "msg": "Iniciar sesion",
        "tipo": "valido"
    },
    {
        "nombre": "Caso Email Inválido",
        "first": "Anabell", "last": "Delgado", "email": "adelgado.com", "msg": "Email sin arroba",
        "tipo": "error"
    },
    {
        "nombre": "Caso Campos Vacíos",
        "first": "", "last": "", "email": "error@test.com", "msg": "",
        "tipo": "error"
    }
]

def ejecutar_test_contacto(datos):
    print(f"\nEjecutando: {datos['nombre']}")

    driver.get("https://webdriveruniversity.com/Contact-Us/contactus.html")

    wait.until(EC.presence_of_element_located((By.NAME, "first_name"))).send_keys(datos['first'])
    driver.find_element(By.NAME, "last_name").send_keys(datos['last'])
    driver.find_element(By.NAME, "email").send_keys(datos['email'])
    driver.find_element(By.NAME, "message").send_keys(datos['msg'])

    driver.find_element(By.XPATH, "//input[@type='submit']").click()

    if datos['tipo'] == "valido":
        try:
            exito = wait.until(EC.visibility_of_element_located((By.ID, "contact_reply")))
            print(f"RESULTADO: Pasó. Mensaje recibido: {exito.text}")
        except:
            print("RESULTADO: Falló. No se encontró mensaje de éxito.")
    else:
        try:
            cuerpo_texto = wait.until(EC.presence_of_element_located((By.TAG_NAME, "body"))).text
            if "Error: all fields are required" in cuerpo_texto or "Error: Invalid email address" in cuerpo_texto:
                print(f"RESULTADO: Pasó. Se detectó el error correctamente.")
            else:
                print("RESULTADO: Falló. El sistema permitió el envío inválido.")
        except:
            print("RESULTADO: Error en la validación.")

try:
    for caso in casos_prueba:
        ejecutar_test_contacto(caso)
        time.sleep(5)
finally:
    print("\nPruebas finalizadas.")
    driver.quit()