export const dynamic = 'force-dynamic';
import { NextRequest } from 'next/server';

export async function POST(request: NextRequest) {
  try {
    const body = await request.json();
    const { email, password } = body;

    const backendResponse = await fetch(`${process.env.NEXT_PUBLIC_BACKEND_URL || 'http://localhost:8000'}/api/auth/signup`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ email, password }),
    });

    // Safely parse the response
    let data;
    try {
      const text = await backendResponse.text();
      data = text ? JSON.parse(text) : {};
    } catch (parseError) {
      return new Response(JSON.stringify({ detail: 'Invalid response from backend' }), {
        status: 500,
        headers: {
          'Content-Type': 'application/json',
        },
      });
    }

    // Ensure the response always has the correct format
    const responsePayload = {
      access_token: data.access_token || '',
      token_type: data.token_type || 'bearer'
    };

    return new Response(JSON.stringify(responsePayload), {
      status: backendResponse.status,
      headers: {
        'Content-Type': 'application/json',
      },
    });
  } catch (error) {
    return new Response(JSON.stringify({ detail: 'Internal server error' }), {
      status: 500,
      headers: {
        'Content-Type': 'application/json',
      },
    });
  }
}