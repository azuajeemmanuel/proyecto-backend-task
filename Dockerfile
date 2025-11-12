FROM node:18-alpine AS frontend-build
WORKDIR /frontend

COPY CRUD-FROTEND-TASK/package*.json ./
RUN npm install --legacy-peer-deps || npm install || true
COPY CRUD-FROTEND-TASK/ ./

RUN (npm run build) \
	|| (npx expo build:web --non-interactive || npx expo export:web --non-interactive) \
	|| (npx react-scripts build) \
	|| true

RUN if [ -d build ]; then mv build out; \
	elif [ -d dist ]; then mv dist out; \
	elif [ -d web-build ]; then mv web-build out; \
	elif [ -d web_build ]; then mv web_build out; \
	elif [ -d web ]; then mv web out; \
	else mkdir -p out && echo "NO_FRONTEND_BUILD" > out/README; fi

FROM python:3.11-slim
WORKDIR /app

COPY CRUD-BACKEND-TASK/requirements.txt ./requirements.txt
RUN pip install --upgrade pip setuptools wheel && \
	pip install --no-cache-dir -r requirements.txt

COPY CRUD-BACKEND-TASK/ /app

COPY --from=frontend-build /frontend/out /app/static

COPY CRUD-FROTEND-TASK/web-build /app/static

EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]