// Network Topology Graph Schema — turtle-island-ca-nu-nunavut-inuit-master-litigation
// Neo4j / Cypher schema mirroring Cuba Baseline Topology_Mapping/
CREATE CONSTRAINT vector_id_unique IF NOT EXISTS FOR (v:EvidenceVector) REQUIRE v.vector_id IS UNIQUE;
CREATE CONSTRAINT actor_name_unique IF NOT EXISTS FOR (a:Actor) REQUIRE a.entity IS UNIQUE;
CREATE CONSTRAINT artifact_id_unique IF NOT EXISTS FOR (s:SourceArtifact) REQUIRE s.source_id IS UNIQUE;

// Node Labels:
// (:EvidenceVector {vector_id, vector_name, year_start, year_end, era, stratum, sector, significance, status, sha256_hash})
// (:Actor {entity, category, first_year, last_year, span_years, vector_count, traceability_tier})
// (:SourceArtifact {source_id, url, http_status, bytes, sha256, captured_at, evidentiary_status})
// (:CorporateLineage {chain_id, title})
// (:StatuteOrCase {citation, jurisdiction, verification_status})

// Relationship Types:
// (:EvidenceVector)-[:LINKED_TO {bidirectional: true}]->(:EvidenceVector)
// (:Actor)-[:PARTICIPATED_IN {role, interest}]->(:EvidenceVector)
// (:EvidenceVector)-[:ANCHORED_BY]->(:SourceArtifact)
// (:EvidenceVector)-[:ANTECEDENT_OF]->(:EvidenceVector)
// (:Actor)-[:SUCCESSOR_OF {instrument, year}]->(:Actor)
// (:CorporateLineage)-[:INCLUDES]->(:EvidenceVector)
// (:EvidenceVector)-[:CITES]->(:StatuteOrCase)
