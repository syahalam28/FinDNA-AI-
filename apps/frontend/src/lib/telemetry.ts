/**
 * Micro-Telemetry Collector and Network Dispatcher.
 */
import { sendTelemetry } from "./api";
import { TelemetryEvent } from "@/types";

export class TelemetryCollector {
  private queue: TelemetryEvent[] = [];
  private flushTimer: NodeJS.Timeout | null = null;
  private readonly flushIntervalMs: number = 2000;

  constructor(flushIntervalMs: number = 2000) {
    this.flushIntervalMs = flushIntervalMs;
  }

  public recordEvent(event: TelemetryEvent, immediate: boolean = false): void {
    this.queue.push(event);

    if (immediate) {
      void this.flush();
      return;
    }

    if (!this.flushTimer) {
      this.flushTimer = setTimeout(() => {
        void this.flush();
      }, this.flushIntervalMs);
    }
  }

  public async flush(): Promise<void> {
    if (this.flushTimer) {
      clearTimeout(this.flushTimer);
      this.flushTimer = null;
    }

    if (this.queue.length === 0) return;

    const eventsToFlush = [...this.queue];
    this.queue = [];

    // Send in parallel / sequence with silent failure resilience
    for (const ev of eventsToFlush) {
      try {
        await sendTelemetry(ev);
      } catch (err) {
        // Micro-telemetry failure should never crash the user experience
        console.warn("[Telemetry] Ingest warning:", err);
      }
    }
  }
}

export const globalTelemetryCollector = new TelemetryCollector();
