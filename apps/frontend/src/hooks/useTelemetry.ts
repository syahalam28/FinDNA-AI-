"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import { globalTelemetryCollector } from "@/lib/telemetry";
import { TelemetryEvent } from "@/types";

interface UseTelemetryOptions {
  sessionId: string;
  missionId: string;
}

export function useTelemetry({ sessionId, missionId }: UseTelemetryOptions) {
  const startTimeRef = useRef<number>(Date.now());
  const lastClickTimeRef = useRef<number>(0);
  const [hoverSwitches, setHoverSwitches] = useState<number>(0);
  const [jitterClicks, setJitterClicks] = useState<number>(0);

  useEffect(() => {
    startTimeRef.current = Date.now();
    setHoverSwitches(0);
    setJitterClicks(0);
  }, [missionId, sessionId]);

  const getLatencyMs = useCallback((): number => {
    return Math.max(0, Date.now() - startTimeRef.current);
  }, []);

  const sendCustomEvent = useCallback(
    (eventType: string, payload: Record<string, unknown> = {}, immediate: boolean = false) => {
      if (!sessionId) return;
      const latencyMs = getLatencyMs();
      const event: TelemetryEvent = {
        session_id: sessionId,
        mission_id: missionId,
        event_type: eventType,
        latency_ms: latencyMs,
        payload,
        client_timestamp: new Date().toISOString(),
      };
      globalTelemetryCollector.recordEvent(event, immediate);
    },
    [sessionId, missionId, getLatencyMs]
  );

  const logHoverSwitch = useCallback(
    (fromOption?: string, toOption?: string) => {
      setHoverSwitches((prev) => {
        const next = prev + 1;
        sendCustomEvent("hover_switch", {
          switch_count: next,
          from_option: fromOption,
          to_option: toOption,
        });
        return next;
      });
    },
    [sendCustomEvent]
  );

  const logClick = useCallback(
    (elementId?: string) => {
      const now = Date.now();
      const timeSinceLastClick = now - lastClickTimeRef.current;
      lastClickTimeRef.current = now;

      // Jitter click threshold: rapid successive clicks < 280ms
      if (timeSinceLastClick < 280 && timeSinceLastClick > 10) {
        setJitterClicks((prev) => {
          const next = prev + 1;
          sendCustomEvent("jitter_click", {
            jitter_count: next,
            interval_ms: timeSinceLastClick,
            element: elementId,
          });
          return next;
        });
      }
    },
    [sendCustomEvent]
  );

  const logChoiceSelected = useCallback(
    (choiceName: string, meta: Record<string, unknown> = {}) => {
      sendCustomEvent(
        "choice_selected",
        {
          choice: choiceName,
          ...meta,
        },
        true // flush immediately on key choice selection
      );
    },
    [sendCustomEvent]
  );

  const logSliderAdjust = useCallback(
    (dimension: string, value: number) => {
      sendCustomEvent("slider_adjust", {
        dimension,
        value,
      });
    },
    [sendCustomEvent]
  );

  return {
    getLatencyMs,
    hoverSwitches,
    jitterClicks,
    logHoverSwitch,
    logClick,
    logChoiceSelected,
    logSliderAdjust,
    sendCustomEvent,
  };
}
