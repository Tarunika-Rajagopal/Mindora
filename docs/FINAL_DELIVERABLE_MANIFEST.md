# Delivery inventory

Paths start at archive root. The working application and reproducible source include the entire backend, frontend, tests and fixture trees. Entry points and locks are listed below. SHA256SUMS.txt covers every payload including this inventory. The external .zip.sha256 sidecar covers the complete container. PASS refers to the documented local scope.

|Purpose|File|Bytes|SHA-256|Status|
|---|---|---:|---|---|
|Working web application|[backend/main.py](../backend/main.py)|9436|16a301ce796b3d8444928aa9552591c4a33993267c4074319e4feb7847d1e789|PASS|
|Working web application|[frontend/app/library/page.tsx](../frontend/app/library/page.tsx)|9698|811fd6ee33ea3c0f8dd626f4ca56c5826215a95312ca9c4ce468f2e763dfc163|PASS|
|Reproducible source code|[backend/requirements.txt](../backend/requirements.txt)|1210|835cc68a6c19c50acd335fb1c5da7d1f5d7a4612e747a06e509138549c954b81|PASS|
|Reproducible source code|[frontend/package-lock.json](../frontend/package-lock.json)|131286|04a8a991014712d7f9d708cad03e042fa7585c6e0c2cf327a6987b5b06b393ac|PASS|
|Reproducible source code|[docs/REPRODUCIBILITY_REPORT.md](../docs/REPRODUCIBILITY_REPORT.md)|2894|3d55ffc362f033d40c1e87e5d3503a2b2d67f41a1ec94efd26fa018f5731bc1c|PASS|
|Setup documentation|[README.md](../README.md)|5278|3c7f73724ddc9a397e288f1d66b83a8f23d37bda99574ac2590be33fd6ea1155|PASS|
|Architecture diagram|[docs/FINAL_ARCHITECTURE.md](../docs/FINAL_ARCHITECTURE.md)|3128|7061806d3349a29808bf5844cfcaf9bf5afdb54f6234332bec3a62c794d36a7d|PASS|
|API integration documentation|[docs/FINAL_API.md](../docs/FINAL_API.md)|2197|592ca6c7a6409d3f9bc65bac8e068631957dbc95acf3e3cf9673bb6acdcbfc1a|PASS|
|API integration documentation|[docs/FINAL_OPENAPI.json](../docs/FINAL_OPENAPI.json)|153291|17c5bdf3a13852b15bff9bb5bbffc3994e36337ca7f9314def734f6c511bd141|PASS|
|Database schema documentation|[docs/FINAL_SCHEMA.md](../docs/FINAL_SCHEMA.md)|11786|d8a39ad58843613b5e3ef9a74e8be5fe2590729ea9191c94104868862ece1083|PASS|
|Test results|[docs/STAGE_20_VALIDATION.md](../docs/STAGE_20_VALIDATION.md)|2511|39b30870200e5a2494a33795c051bde34f348553bfb67f35b7e5db2a6d4c2827|PASS|
|Test results|[docs/FINAL_SECURITY_REPORT.md](../docs/FINAL_SECURITY_REPORT.md)|2341|ff3cc8d496e2de7e6edde13423771c2afad8a513ef44c7cc085cbcfff2e54cb3|PASS|
|Test results|[docs/FINAL_ROBUSTNESS_REPORT.md](../docs/FINAL_ROBUSTNESS_REPORT.md)|1716|7f0fee8e5c3f8f4420adf7cca2b565cdd29b709623d188d4de2d3e3814f3b527|PASS|
|Test results|[docs/FINAL_PERFORMANCE_REPORT.md](../docs/FINAL_PERFORMANCE_REPORT.md)|2026|e1f84d505a92523068a5c2882ac7f6f149844716a879db3ab844962462099b54|PASS|
|Evaluation report|[docs/FINAL_AI_EVALUATION.md](../docs/FINAL_AI_EVALUATION.md)|2384|4afba18e0bad40e730a984b9340eb2b46b639374ca6fab04ac5c4f45b5fe381f|PASS|
|Evaluation report|[docs/FINAL_PROTOCOL.md](../docs/FINAL_PROTOCOL.md)|998|1804ddfc643e8fb8c3f67c6fe178117ac5e1e8c39def53a13e95d77256cffde1|PASS|
|API usage and cost report|[docs/FINAL_API_EXPENDITURE.md](../docs/FINAL_API_EXPENDITURE.md)|1101|b8e44362165684307750a4e51c0a1ea4515375fa292d107cb53337fcf5edf505|PASS|
|API usage and cost report|[docs/FINAL_SARVAM_VERIFICATION.md](../docs/FINAL_SARVAM_VERIFICATION.md)|4455|9b1bfae224587288eb494bf73564e6bfbdf9850415d7aeb67b8b4b0c4e69b2a9|PASS|
|Known limitations|[docs/FINAL_LIMITATIONS.md](../docs/FINAL_LIMITATIONS.md)|1847|568dee3735d061919dafb27e18b52155c7fd3a3f2fd1a50e931b3fcb84075104|PASS|
|Demo video|[demo/BIBLION.mp4](../demo/BIBLION.mp4)|3097168|6cebc18dcd544940c0c558178f736403be2eb239eb480e324a37b55e83459a8e|PASS|
|Demo video|[demo/storyboard.html](../demo/storyboard.html)|10613|069af4c43ec5b01ac1de9e0765bc5f1179063818d36fc09f565b76bcab424755|PASS|
|Demo video|[docs/DEMO_GUIDE.md](../docs/DEMO_GUIDE.md)|5430|370436a0dfd827c0682b9e302325dffda630b3d30a4e2d290baa1c3e6ba2112b|PASS|
|Presentation deck|[demo/BIBLION.pdf](../demo/BIBLION.pdf)|749723|562dba84d3add50bb8058639ddf3899cfb76d64a020ad41d993e80d339c58d4b|PASS|
|Presentation deck|[demo/BIBLION.html](../demo/BIBLION.html)|9251|bc162a57048399b165a2c87f77ea8d70b1c795ef9287adbc53b1be6974fc34c3|PASS|
|Presentation deck|[docs/HACKATHON_PITCH.md](../docs/HACKATHON_PITCH.md)|4035|78fdffc0eea58a844ff873d6ecc1b9c57ca1c3cccac98a0e2e6d9e20b90d229d|PASS|
|Judge interview preparation|[docs/TECHNICAL_JUDGE_QA.md](../docs/TECHNICAL_JUDGE_QA.md)|6826|8413542e8a8caf1552c0a8255d4efde381862a42bb9607868ef884e08d65dbbf|PASS|
|Judge interview preparation|[docs/FINAL_JUDGE_REVIEW.md](../docs/FINAL_JUDGE_REVIEW.md)|3363|580683a459b65e1c5731104898bd03441ded017207ead09b72c0514ec4cc2821|PASS|
|Certification|[docs/FINAL_CERTIFICATION.md](../docs/FINAL_CERTIFICATION.md)|12277|29cd9acdb989e54cb5c03d7048f585a9a44d9e740028ba318e78b0642597d294|PASS|
|Certification|[docs/FINAL_REQUIREMENTS_TRACEABILITY.md](../docs/FINAL_REQUIREMENTS_TRACEABILITY.md)|24079|20387d8d24f9d07743bcd8242326abaebd6e89d0836cffe7e3b8294ea99ef6c2|PASS|
|Certification|[docs/FINAL_MODULES.md](../docs/FINAL_MODULES.md)|14693|b3c46e0b27774e541ed9267e1567330dfa59cc38ab1a6fe76beeb5fdc0e977ba|PASS|
|Certification|[docs/FINAL_TARGETED_CLOSURE_REPORT.md](../docs/FINAL_TARGETED_CLOSURE_REPORT.md)|1293|c952ffa28a3cf7b519445219b8aeec4cdc90b02b8e6e07389a4264c0a6fad98c|PASS|
