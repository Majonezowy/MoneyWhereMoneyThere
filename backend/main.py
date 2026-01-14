from fastapi.responses import JSONResponse
from fastapi import FastAPI

import importlib
import os

app = FastAPI(root_path="/api")

@app.get("/")
def root():
    return JSONResponse(content={
        "version": "0.1",
        "started": "14.01.2026"
    })

def main() -> None:
    DIRS = [ "endpoints", "v2" ]
    
    routers_dir = os.path.join(os.path.dirname(__file__), *DIRS)

    if not os.path.exists(routers_dir):
        raise ValueError(f"The directory {routers_dir} does not exist.")
    
    module_path = '.'.join(DIRS)

    for file in os.listdir(routers_dir):
        if not file.endswith(".py"):
            continue

        module_name = f"{module_path}.{file[:-3]}"

        module = importlib.import_module(module_name)

        if hasattr(module, "router"):
            app.include_router(module.router)

try:
    main()

except ( Exception, KeyboardInterrupt ) as e:
    print(e)




"""
1. ustawiasz budżet
2. kategorie
3. dodawanie/usuwanie itemów zakupionych w kategoriach
4. pod koniec miesiąca wynyki 

"""



