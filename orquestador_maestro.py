from prefect import flow, task
import subprocess

@task(name="Sincronizar Airbyte")
def run_airbyte():
    # Aquí simulamos el gatillo de Airbyte. 
    print("Iniciando sincronización de PokeAPI y CSV en Airbyte...")
    return True

@task(name="Ejecutar Transformación dbt")
def run_dbt_transform():
    dbt_path = r"C:\Users\emwag\AppData\Local\Programs\Python\Python313\Scripts\dbt.exe"
    result = subprocess.run([dbt_path, "run"], capture_output=True, text=True)
    print(result.stdout)
    return result.returncode == 0

@task(name="Validar Calidad de Datos")
def run_dbt_tests():
    dbt_path = r"C:\Users\emwag\AppData\Local\Programs\Python\Python313\Scripts\dbt.exe"
    result = subprocess.run([dbt_path, "test", "--select", "pokemon_final"], capture_output=True, text=True)
    print(result.stdout)
    return result.returncode == 0

@flow(name="Pipeline End-to-End Pokemon Economy")
def main_flow():
    # El orden lógico del director de orquesta
    if run_airbyte():
        if run_dbt_transform():
            run_dbt_tests()

if __name__ == "__main__":
    main_flow()