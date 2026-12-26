FROM node:16-alpine

ENV BACKEND_URL=http://172.17.1.254:5000/

WORKDIR /app

COPY . .

RUN npm install

ENTRYPOINT ["npm"]

CMD ["start"]