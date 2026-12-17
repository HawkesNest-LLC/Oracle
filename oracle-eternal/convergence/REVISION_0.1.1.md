# Adversarial checkpoint (2026-12-16)

Prior exact commit f0363fb8c5e8ca0c9e590fb90ac9d92b5bf34030 remains available
for Claude's independent review. REG reproduced an alias-reimport defect:
after revoking a source, the same source reference and bytes could be entered
under a new key and exported again.

Candidate amendment conservatively scopes revocation to all existing records
with matching source reference OR exact SHA-256, rejects future matching
reimports, and treats a matching local-only source as local-only for transport.
It does not detect paraphrases, semantically equivalent copies, different
encodings, or malicious operators. An independent review remains required.

21/21 candidate tests passed, including four new regression tests. 23/23
original tests passed in the same environment before this patch; no original
module changed. Existing smoke-test receipts are from v0.1 and remain valid
as historical receipts, not evidence this revision underwent live model testing.

Linux launch invoked twice with a temporary XDG_DATA_HOME at v0.1, with
idempotent queue import and 19 retained events. Windows launch not executed here.
Existing repository Amplify Security workflow run 49975726771 failed at v0.1.
Log retrieval returned BlobNotFound; cause unknown. Do not merge or deploy.
