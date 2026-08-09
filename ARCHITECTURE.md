# Agent Architecture Notes

## Core Idea

The interesting part of an AI robotics stack is not "the model answered." The interesting part is where model authority stops.

In this demo:

1. the user expresses an intent
2. the mission planner resolves a mission mode
3. the VLM output is constrained to visual facts and target framing
4. a local validator checks contract and safety rules
5. a pose selector turns target framing into candidate camera poses
6. a safety gate returns a dry-run plan rather than executable movement

## Why This Is Agentic

This architecture is agentic because it has:

- explicit state
- a planning layer
- structured tools / modules
- local arbitration rules
- auditable outputs
- a feedback-oriented result object

It is not just a model wrapper.

## State Inputs

- user instruction
- mission mode
- reference-image flag
- VLM perception facts
- current target framing profile
- pose-library candidates

## Safety Principle

The model is treated as a perception-and-framing component, not an execution authority.

That means:

- no direct PX4 command generation
- no direct ROS goal generation
- no model-authored takeoff / land / arm actions
- forbidden fields are rejected early

## Execution Boundary

In a real system, the next layer might adapt a validated plan into MAVROS, VINS, PX4, or obstacle-aware local-planner targets.

This public demo intentionally stops before that point and outputs:

- selected pose ids
- relative offsets
- a dry-run action summary
- `execution_enabled = false`
