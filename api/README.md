# API local del vault AGA

V1 minima para exponer el vault de Obsidian como backend de busqueda para un GPT.

## Instalar

```powershell
py -m pip install -r api/requirements.txt
```

## Configurar token

Defini un token antes de levantar la API:

```powershell
$env:API_TOKEN="cambia-esto-por-un-token-largo"
```

## Ejecutar

```powershell
py -m uvicorn api.main:app --reload
```

La API queda en:

```txt
http://127.0.0.1:8000
```

## Endpoints

- `GET /health`
- `GET /search?q=recta plano`
- `GET /explain-context?q=determinantes`
- `GET /note/Ecuaciones_del_plano_machete`
- `GET /reload`

Todos salvo `/health` requieren:

```txt
Authorization: Bearer TU_TOKEN
```

## Criterio de ranking inicial

- prioriza `01_Que_Entra_Y_Que_No.md`
- prioriza machetes
- prioriza `02_Ruta_De_Estudio.md`
- penaliza proyecciones y temas marcados como no prioritarios

## Fuente

La API lee directamente:

```txt
AGA_Algebra_Vault/
```
