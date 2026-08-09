# Project Notes

## Short Summary

I designed a constrained VLM-agent pipeline for drone photography tasks. The model is only allowed to output structured perception and framing targets. Local validators, a pose selector, and a dry-run safety gate retain planning authority and explicitly prevent direct model-to-flight control.

## Extended Summary

The system is agentic because it is not just "user prompt in, model text out."

It has:

- explicit state through mission modes like quick, precision, and director
- a structured perception contract instead of free-form text
- a validation layer that rejects unsafe control-like fields
- a planning layer that maps framing intent into candidate camera poses
- a safety gate that keeps the output as a dry-run plan

In a larger robotics stack, that dry-run plan could sit upstream of VINS, MAVROS, PX4, and a local planner, but the execution authority would still be a separate layer.

## Useful Discussion Topics

- why model outputs should be contract-based in robotics
- how to keep LLM authority below the execution boundary
- why dry-run planning is useful before field execution
- how mission modes help simplify planning policy
- how to talk honestly about VLM, planning, and safety without overselling "autonomy"
