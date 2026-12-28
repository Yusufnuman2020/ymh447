#!/usr/bin/env bash
set -euo pipefail

proje="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
surum="3.9.1"
calisma="${DIVVY_KAFKA_DIR:-$proje/.calisma/kafka}"
mkdir -p "$calisma"
calisma="$(cd "$calisma" && pwd)"
kafka="${KAFKA_DIST:-$calisma/kafka_2.13-$surum}"
if [[ ! -x "$kafka/bin/kafka-server-start.sh" ]]; then
  if [[ -n "${KAFKA_DIST:-}" ]]; then
    echo "KAFKA_DIST geçerli bir Kafka 3.9.1 dağıtımını göstermiyor." >&2
    exit 1
  fi
  java -version
  echo "Apache Kafka $surum indiriliyor..."
  curl -fL --retry 2 "https://archive.apache.org/dist/kafka/$surum/kafka_2.13-$surum.tgz" \
    -o "$calisma/kafka.tgz"
  tar -xzf "$calisma/kafka.tgz" -C "$calisma"
fi

config="$calisma/server.properties"
cat > "$config" <<PROPS
process.roles=broker,controller
node.id=1
controller.quorum.voters=1@127.0.0.1:9093
listeners=PLAINTEXT://127.0.0.1:9092,CONTROLLER://127.0.0.1:9093
advertised.listeners=PLAINTEXT://127.0.0.1:9092
controller.listener.names=CONTROLLER
listener.security.protocol.map=CONTROLLER:PLAINTEXT,PLAINTEXT:PLAINTEXT
inter.broker.listener.name=PLAINTEXT
log.dirs=$calisma/logs
num.partitions=2
offsets.topic.replication.factor=1
transaction.state.log.replication.factor=1
transaction.state.log.min.isr=1
group.initial.rebalance.delay.ms=0
auto.create.topics.enable=false
PROPS

export KAFKA_HEAP_OPTS="${KAFKA_HEAP_OPTS:--Xms256m -Xmx512m}"
if [[ ! -f "$calisma/logs/meta.properties" ]]; then
  kimlik="$("$kafka/bin/kafka-storage.sh" random-uuid)"
  "$kafka/bin/kafka-storage.sh" format --cluster-id "$kimlik" --config "$config"
fi
exec "$kafka/bin/kafka-server-start.sh" "$config"
