
# GeoPulse — Week 2 Integration Status

**Date:** 30 November 2026
**Branch:** aswin-project-integration

## Integration Responsibilities

| Workstream | Owner | Dependency |
|---|---|---|
| GPS Data Generation | Prasuna | Initial dataset |
| Data Cleaning & Validation | Poojitha | Generated GPS dataset |
| SQL Import & Analysis | Srivaishnavi | Cleaned dataset |
| Spatial Analysis & Integration | Ashwin | Validated dataset and SQL outputs |

## Integration Workflow

Prasuna → Poojitha → Srivaishnavi → Ashwin

## Integration Requirements

- Maintain consistent column names across all stages.
- Preserve DeviceID, Latitude, Longitude and Timestamp.
- Validate records before transferring between workstreams.
- Document issues and changes during data preparation.
- Keep team work on individual branches.
- Integrate changes into the integration branch after review.
- Do not merge into main before final team review.

## Next Integration Steps

1. Confirm the generated dataset is finalized.
2. Review the cleaned dataset and validation results.
3. Verify SQL import and analytical outputs.
4. Integrate spatial analysis outputs.
5. Perform final project-wide validation.