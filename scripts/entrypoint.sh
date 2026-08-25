#!/usr/bin/env bash
set -euo pipefail

ROLE="${ROLE:-}"

case "$ROLE" in
  namenode)
    mkdir -p /data/name
    if [ ! -f /data/name/current/VERSION ]; then
      echo "Formatando NameNode pela primeira vez..."
      hdfs namenode -format -force -nonInteractive
    fi
    exec hdfs namenode
    ;;
  datanode)
    mkdir -p /data/data
    exec hdfs datanode
    ;;
  resourcemanager)
    exec yarn resourcemanager
    ;;
  nodemanager)
    exec yarn nodemanager
    ;;
  *)
    echo "ROLE inválido: '$ROLE'"
    echo "Use: namenode, datanode, resourcemanager ou nodemanager."
    exit 1
    ;;
esac
