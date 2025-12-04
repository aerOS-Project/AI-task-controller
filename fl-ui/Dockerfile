# Etapa de compilación
FROM node:20.11.0-alpine AS build-stage

# Establece el directorio de trabajo
WORKDIR /app

# Copia solo package.json y package-lock.json para aprovechar la cache de Docker
COPY package*.json ./

# Instala dependencias con opción para evitar conflictos
RUN npm install --legacy-peer-deps

# Actualiza browserslist y limpia cache de npm
RUN npx update-browserslist-db@latest || true
RUN npm cache clean --force

# Copia el resto de los archivos del proyecto
COPY . .

# Compila el proyecto
RUN npm run build

# Etapa de producción
FROM nginx:alpine AS production-stage

# Copia los archivos compilados desde la etapa de compilación
COPY --from=build-stage /app/dist /usr/share/nginx/html

COPY ./docker/nginx/nginx.conf /etc/nginx/conf.d/default.conf
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]

