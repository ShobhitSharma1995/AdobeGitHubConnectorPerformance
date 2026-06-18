#!/usr/bin/env python3
"""
Generates DITA content files for AEM + PGSql benchmark testing.
Creates folders: 10, 100, 1K, 5K, 10K, 20K, 50K DitaContenttesting
Each folder contains the corresponding number of mixed DITA files
(concept, task, reference) with varying small-to-medium sizes.
"""

import os
import random
import string

FOLDER_COUNTS = [
    ("10DitaContenttesting", 10),
    ("100DitaContenttesting", 100),
    ("1KDitaContenttesting", 1_000),
    ("5KDitaContenttesting", 5_000),
    ("10KDitaContenttesting", 10_000),
    ("20KDitaContenttesting", 20_000),
    ("50KDitaContenttesting", 50_000),
]

TOPIC_TYPES = ["concept", "task", "reference"]

# Domain vocabulary for realistic varied content
DOMAINS = [
    "cloud infrastructure", "data migration", "API integration", "content management",
    "user authentication", "performance tuning", "disaster recovery", "network security",
    "database indexing", "cache invalidation", "load balancing", "microservices",
    "CI/CD pipelines", "container orchestration", "observability", "schema evolution",
    "event streaming", "message queuing", "service mesh", "rate limiting",
]

VERBS = [
    "configure", "deploy", "monitor", "optimize", "troubleshoot", "validate",
    "migrate", "synchronize", "provision", "audit", "automate", "scale",
    "secure", "integrate", "manage", "analyze", "restore", "upgrade",
]

ADJECTIVES = [
    "distributed", "scalable", "resilient", "high-availability", "fault-tolerant",
    "containerized", "serverless", "event-driven", "real-time", "asynchronous",
    "idempotent", "stateless", "encrypted", "federated", "clustered",
]

PARAGRAPHS = [
    "This component provides a robust mechanism for handling large-scale data operations "
    "across distributed environments. It ensures consistency and reliability through "
    "well-defined transactional boundaries and retry semantics.",

    "The configuration requires careful attention to resource limits and timeout values. "
    "Incorrect settings may lead to degraded throughput or connection pool exhaustion "
    "under sustained load conditions.",

    "Monitoring should be enabled at the service boundary to capture latency percentiles, "
    "error rates, and throughput metrics. These signals are essential for capacity planning "
    "and incident response.",

    "Authentication tokens are short-lived and must be refreshed before expiry. "
    "Implement a background refresh mechanism to avoid disruption during peak traffic "
    "windows.",

    "Data integrity is maintained through write-ahead logging and periodic checkpoints. "
    "Recovery procedures must be tested regularly to ensure the RTO and RPO targets "
    "are met.",

    "Partitioning strategy directly impacts query performance at scale. Choose partition "
    "keys that distribute load evenly and avoid hot spots in the storage layer.",

    "Rate limiting is applied at the gateway level to protect downstream services from "
    "traffic spikes. Configure burst allowances carefully to avoid false throttling of "
    "legitimate clients.",

    "Schema changes follow a backward-compatible evolution policy. Additive changes are "
    "deployed independently; breaking changes require coordinated versioning across all "
    "consumers.",

    "Secrets are stored in an encrypted vault and injected at runtime via environment "
    "variables. Never embed credentials directly in configuration files or container "
    "images.",

    "Health checks are registered at startup and polled every thirty seconds. A failing "
    "health check triggers automatic removal from the load balancer pool and alerts "
    "the on-call engineer.",
]

STEP_ACTIONS = [
    "Log in to the administration console using your credentials.",
    "Navigate to the configuration panel and select the target environment.",
    "Click <uicontrol>Add</uicontrol> to open the new resource dialog.",
    "Enter the required parameters in the fields provided.",
    "Review the summary and click <uicontrol>Apply</uicontrol> to save changes.",
    "Verify the operation completed successfully by checking the status indicator.",
    "Run a connectivity test to confirm the endpoint is reachable.",
    "Save the configuration file and restart the service to apply updates.",
    "Check the audit log to confirm the action was recorded correctly.",
    "Notify the team via the operations channel that the change is live.",
]

PROPERTIES = [
    ("Connection Timeout", "30s", "Maximum wait time before a connection attempt fails."),
    ("Max Pool Size", "50", "Upper bound on concurrent database connections."),
    ("Retry Limit", "3", "Number of retry attempts before the operation is aborted."),
    ("Batch Size", "500", "Number of records processed per transaction."),
    ("Cache TTL", "300s", "Time-to-live for cached responses before re-validation."),
    ("Log Level", "INFO", "Verbosity of the service log output."),
    ("Heap Size", "2048m", "JVM heap allocation for the service process."),
    ("Thread Pool", "20", "Number of worker threads available for request processing."),
    ("Idle Timeout", "600s", "Duration before an idle connection is released."),
    ("Sync Interval", "60s", "Frequency of background synchronization jobs."),
]


def uid(n=8):
    return ''.join(random.choices(string.ascii_lowercase + string.digits, k=n))


def random_title(domain, verb, adj):
    templates = [
        f"{adj.capitalize()} {domain} {verb} guide",
        f"How to {verb} {adj} {domain}",
        f"{domain.capitalize()} {verb} reference",
        f"{verb.capitalize()} {adj} {domain} systems",
        f"Overview of {adj} {domain} {verb} patterns",
    ]
    return random.choice(templates)


def make_concept(file_id, domain, verb, adj, size):
    title = random_title(domain, verb, adj)
    short_desc = (
        f"This concept topic explains the principles behind {adj} {domain} "
        f"and how to {verb} it effectively in production environments."
    )
    n_paras = 1 if size == "small" else random.randint(2, 4)
    body_paras = "".join(
        f"    <p>{p}</p>\n" for p in random.sample(PARAGRAPHS, min(n_paras, len(PARAGRAPHS)))
    )

    section = ""
    if size == "medium":
        section = (
            f"    <section id=\"considerations-{file_id}\">\n"
            f"      <title>Key Considerations</title>\n"
            f"      <p>When planning {adj} {domain} deployments, account for the following:</p>\n"
            f"      <ul>\n"
            f"        <li>Ensure the {verb} pipeline is idempotent across retries.</li>\n"
            f"        <li>Validate all inputs at the service boundary before processing.</li>\n"
            f"        <li>Document rollback procedures before initiating any {verb} operation.</li>\n"
            f"      </ul>\n"
            f"    </section>\n"
        )

    return (
        f'<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<!DOCTYPE concept PUBLIC "-//OASIS//DTD DITA Concept//EN" "concept.dtd">\n'
        f'<concept id="concept-{file_id}" xml:lang="en-US">\n'
        f'  <title>{title}</title>\n'
        f'  <shortdesc>{short_desc}</shortdesc>\n'
        f'  <conbody>\n'
        f'{body_paras}'
        f'{section}'
        f'  </conbody>\n'
        f'</concept>\n'
    )


def make_task(file_id, domain, verb, adj, size):
    title = f"{verb.capitalize()} {adj} {domain}"
    short_desc = (
        f"Follow these steps to {verb} the {adj} {domain} component "
        f"in your environment."
    )
    n_steps = 3 if size == "small" else random.randint(5, 8)
    steps = random.sample(STEP_ACTIONS, min(n_steps, len(STEP_ACTIONS)))
    steps_xml = "".join(f"      <step><cmd>{s}</cmd></step>\n" for s in steps)

    prereq = ""
    result = ""
    if size == "medium":
        prereq = (
            f"  <prereq>Ensure you have administrator access and that the {domain} "
            f"service is running before proceeding.</prereq>\n"
        )
        result = (
            f"  <result>The {adj} {domain} is now configured. "
            f"Verify the status in the monitoring dashboard.</result>\n"
        )

    return (
        f'<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<!DOCTYPE task PUBLIC "-//OASIS//DTD DITA Task//EN" "task.dtd">\n'
        f'<task id="task-{file_id}" xml:lang="en-US">\n'
        f'  <title>{title}</title>\n'
        f'  <shortdesc>{short_desc}</shortdesc>\n'
        f'  <taskbody>\n'
        f'{prereq}'
        f'    <steps>\n'
        f'{steps_xml}'
        f'    </steps>\n'
        f'{result}'
        f'  </taskbody>\n'
        f'</task>\n'
    )


def make_reference(file_id, domain, verb, adj, size):
    title = f"{adj.capitalize()} {domain} — {verb} parameters"
    short_desc = (
        f"Reference for the configuration parameters used when you {verb} "
        f"a {adj} {domain} deployment."
    )
    n_props = 3 if size == "small" else random.randint(5, 9)
    props = random.sample(PROPERTIES, min(n_props, len(PROPERTIES)))
    rows = "".join(
        f"        <row>\n"
        f"          <entry>{name}</entry>\n"
        f"          <entry>{default}</entry>\n"
        f"          <entry>{desc}</entry>\n"
        f"        </row>\n"
        for name, default, desc in props
    )

    notes = ""
    if size == "medium":
        notes = (
            f"  <section id=\"notes-{file_id}\">\n"
            f"    <title>Usage Notes</title>\n"
            f"    <p>All parameters are case-sensitive. Changes take effect after "
            f"the service is restarted. Consult the {domain} administrator guide "
            f"for environment-specific override instructions.</p>\n"
            f"  </section>\n"
        )

    return (
        f'<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<!DOCTYPE reference PUBLIC "-//OASIS//DTD DITA Reference//EN" "reference.dtd">\n'
        f'<reference id="ref-{file_id}" xml:lang="en-US">\n'
        f'  <title>{title}</title>\n'
        f'  <shortdesc>{short_desc}</shortdesc>\n'
        f'  <refbody>\n'
        f'    <table>\n'
        f'      <tgroup cols="3">\n'
        f'        <colspec colname="param"/>\n'
        f'        <colspec colname="default"/>\n'
        f'        <colspec colname="desc"/>\n'
        f'        <thead>\n'
        f'          <row>\n'
        f'            <entry>Parameter</entry>\n'
        f'            <entry>Default</entry>\n'
        f'            <entry>Description</entry>\n'
        f'          </row>\n'
        f'        </thead>\n'
        f'        <tbody>\n'
        f'{rows}'
        f'        </tbody>\n'
        f'      </tgroup>\n'
        f'    </table>\n'
        f'{notes}'
        f'  </refbody>\n'
        f'</reference>\n'
    )


MAKERS = {
    "concept": make_concept,
    "task": make_task,
    "reference": make_reference,
}

SIZES = ["small", "medium"]


def generate_file(file_id):
    topic_type = random.choice(TOPIC_TYPES)
    domain = random.choice(DOMAINS)
    verb = random.choice(VERBS)
    adj = random.choice(ADJECTIVES)
    size = random.choice(SIZES)
    content = MAKERS[topic_type](file_id, domain, verb, adj, size)
    filename = f"{topic_type}_{file_id}.dita"
    return filename, content


def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    random.seed(42)  # reproducible output

    for folder_name, count in FOLDER_COUNTS:
        folder_path = os.path.join(base_dir, folder_name)
        os.makedirs(folder_path, exist_ok=True)
        print(f"Generating {count} files in {folder_name}/...")

        for i in range(count):
            file_id = f"{uid()}-{i:06d}"
            filename, content = generate_file(file_id)
            with open(os.path.join(folder_path, filename), "w", encoding="utf-8") as f:
                f.write(content)

            if (i + 1) % 1000 == 0 or (i + 1) == count:
                print(f"  {i + 1}/{count}")

        print(f"  Done: {folder_name}/")

    print("\nAll folders generated successfully.")


if __name__ == "__main__":
    main()
