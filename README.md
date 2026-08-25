# Hadoop 3.5.0 — Cluster Multi-node para aula

Projeto didático com:

- 1 NameNode
- 3 DataNodes
- 1 ResourceManager
- 3 NodeManagers
- HDFS com replicação 3
- MapReduce sobre YARN

## Requisitos

- Docker Desktop ou Docker Engine
- Docker Compose v2
- Aproximadamente 6 GB de RAM livres recomendados

## Inicialização

```bash
docker compose up -d --build
docker compose ps
```

Interfaces:

- NameNode: <http://localhost:9870>
- ResourceManager: <http://localhost:8088>

## Encerrar sem apagar os dados

```bash
docker compose down
```

## Encerrar e apagar os volumes

```bash
docker compose down -v
```

> `down -v` apaga o HDFS deste laboratório.
