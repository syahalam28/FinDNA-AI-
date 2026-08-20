"use client";

import { useCallback, useState } from "react";
import { useRouter } from "next/navigation";
import { startAssessment, submitAssessment } from "@/lib/api";
import {
  AssessmentSubmissionRequest,
  FinancialDNAResult,
  Mission1Payload,
  Mission2Payload,
  Mission3Payload,
  Mission4Payload,
} from "@/types";

export function useAssessment() {
  const router = useRouter();
  const [sessionId, setSessionId] = useState<string | null>(null);
  const [userId, setUserId] = useState<string>("user_cimb_" + Math.floor(1000 + Math.random() * 9000));
  const [userName, setUserName] = useState<string>("Aiman Rahim");
  const [currentStep, setCurrentStep] = useState<number>(0); // 0: Onboarding, 1: M1, 2: M2, 3: M3, 4: M4, 5: Submitting
  const [isStarting, setIsStarting] = useState<boolean>(false);
  const [isSubmitting, setIsSubmitting] = useState<boolean>(false);
  const [error, setError] = useState<string | null>(null);
  const [dnaResult, setDnaResult] = useState<FinancialDNAResult | null>(null);

  // Stored Mission Payloads
  const [m1Payload, setM1Payload] = useState<Mission1Payload | null>(null);
  const [m2Payload, setM2Payload] = useState<Mission2Payload | null>(null);
  const [m3Payload, setM3Payload] = useState<Mission3Payload | null>(null);
  const [m4Payload, setM4Payload] = useState<Mission4Payload | null>(null);

  const start = useCallback(
    async (customUserId?: string, customUserName?: string) => {
      setIsStarting(true);
      setError(null);
      const uid = customUserId || userId;
      const uname = customUserName || userName;
      try {
        const res = await startAssessment({
          user_id: uid,
          user_name: uname,
          referral_source: "cimb_clicks_web",
        });
        setSessionId(res.session_id);
        setUserId(res.user_id);
        setUserName(uname);
        setCurrentStep(1); // Jump to Mission 1
        return res.session_id;
      } catch (err) {
        console.warn("Backend API offline or unreachable, initiating local session fallback:", err);
        const fallbackSessionId = `sess_local_${Date.now()}`;
        setSessionId(fallbackSessionId);
        setUserId(uid);
        setUserName(uname);
        setCurrentStep(1);
        return fallbackSessionId;
      } finally {
        setIsStarting(false);
      }
    },
    [userId, userName]
  );

  const handleCompleteMission1 = useCallback((payload: Mission1Payload) => {
    setM1Payload(payload);
    setCurrentStep(2); // Jump to Mission 2
  }, []);

  const handleCompleteMission2 = useCallback((payload: Mission2Payload) => {
    setM2Payload(payload);
    setCurrentStep(3); // Jump to Mission 3
  }, []);

  const handleCompleteMission3 = useCallback((payload: Mission3Payload) => {
    setM3Payload(payload);
    setCurrentStep(4); // Jump to Mission 4
  }, []);

  const handleCompleteMission4AndSubmit = useCallback(
    async (payload: Mission4Payload) => {
      if (!sessionId || !m1Payload || !m2Payload || !m3Payload) {
        setError("Incomplete mission sequence. Please complete all preceding challenges.");
        return;
      }

      setM4Payload(payload);
      setIsSubmitting(true);
      setCurrentStep(5); // Submitting state
      setError(null);

      try {
        const submissionRequest: AssessmentSubmissionRequest = {
          session_id: sessionId,
          user_id: userId,
          mission_1: m1Payload,
          mission_2: m2Payload,
          mission_3: m3Payload,
          mission_4: payload,
        };

        const result = await submitAssessment(submissionRequest);
        setDnaResult(result);
        router.push(`/dna/${sessionId}`);
        return result;
      } catch (err) {
        console.warn("Backend submit offline or unreachable, proceeding to DNA portal with local session:", err);
        // Seamlessly route to DNA results page which has local archetype synthesis fallback
        router.push(`/dna/${sessionId}`);
      } finally {
        setIsSubmitting(false);
      }
    },
    [sessionId, userId, m1Payload, m2Payload, m3Payload, router]
  );

  return {
    sessionId,
    userId,
    userName,
    currentStep,
    isStarting,
    isSubmitting,
    error,
    dnaResult,
    m1Payload,
    m2Payload,
    m3Payload,
    m4Payload,
    setUserId,
    setUserName,
    setCurrentStep,
    start,
    handleCompleteMission1,
    handleCompleteMission2,
    handleCompleteMission3,
    handleCompleteMission4AndSubmit,
  };
}
