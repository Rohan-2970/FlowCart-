import { NextResponse } from "next/server";
import { caseStudy } from "@/data/caseStudy";

export async function GET() {
  return NextResponse.json({
    ...caseStudy,
    generatedAt: new Date().toISOString()
  });
}
