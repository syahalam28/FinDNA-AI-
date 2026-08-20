"use client";

import * as React from "react";
import { MissionWizard } from "@/components/missions/MissionWizard";

export default function AssessmentPage() {
  return (
    <div className="min-h-[calc(100vh-4rem)] py-8 px-4 sm:px-6 lg:px-8">
      <MissionWizard />
    </div>
  );
}
