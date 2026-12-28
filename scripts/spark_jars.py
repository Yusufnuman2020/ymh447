"""PySpark dağıtımında bulunmayan sürüme sabitlenmiş JVM bağımlılıkları."""

from pathlib import Path
import shutil
from urllib.request import urlopen

MAVEN = "https://repo.maven.apache.org/maven2"
COORDINATES = (
    ("org.apache.spark", "spark-sql-kafka-0-10_2.13", "4.0.1"),
    ("org.apache.spark", "spark-token-provider-kafka-0-10_2.13", "4.0.1"),
    ("org.apache.kafka", "kafka-clients", "3.9.1"),
    ("org.apache.commons", "commons-pool2", "2.12.0"),
    ("io.graphframes", "graphframes-spark4_2.13", "0.10.1"),
    ("io.graphframes", "graphframes-graphx-spark4_2.13", "0.10.1"),
)


def prepare(directory: Path) -> str:
    """JAR dosyalarını Maven Central'dan yerel önbelleğe alır."""
    directory.mkdir(parents=True, exist_ok=True)
    paths = []
    for group, artifact, version in COORDINATES:
        filename = f"{artifact}-{version}.jar"
        path = directory / filename
        if not path.exists():
            remote = f"{MAVEN}/{group.replace('.', '/')}/{artifact}/{version}/{filename}"
            partial = path.with_suffix(".part")
            with urlopen(remote, timeout=90) as response, partial.open("wb") as output:
                shutil.copyfileobj(response, output)
            partial.replace(path)
        paths.append(str(path.resolve()))
    return ",".join(paths)
