export const dynamic = 'force-dynamic';
import { NextRequest } from 'next/server';

export async function POST(request: NextRequest) {
  try {
    const body = await request.json();
    const { message, conversation_id } = body;

    const backendResponse = await fetch(`${process.env.NEXT_PUBLIC_BACKEND_URL || 'http://localhost:8000'}/api/chat`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ message, conversation_id }),
    });

    // Pass through the exact status code from backend
    const status = backendResponse.status;
    
    // Safely parse the response
    let data;
    try {
      const text = await backendResponse.text();
      
      // Check if the response is empty
      if (!text || text.trim() === '') {
        data = { response: "Server returned an empty response" };
      } else {
        data = JSON.parse(text);
        
        // Check if the parsed object is empty
        if (data && typeof data === 'object' && Object.keys(data).length === 0) {
          data = { response: "Server returned an empty response" };
        }
      }
    } catch (parseError) {
      return new Response(JSON.stringify({ 
        response: 'Invalid response from backend', 
        message: 'Backend returned invalid JSON format' 
      }), {
        status: 500,
        headers: {
          'Content-Type': 'application/json',
        },
      });
    }

    return new Response(JSON.stringify(data), {
      status: status,
      headers: {
        'Content-Type': 'application/json',
      },
    });
  } catch (error: any) {
    console.error('Chat API error:', error);
    return new Response(JSON.stringify({
      detail: 'Internal server error',
      message: error.message || 'An unexpected error occurred'
    }), {
      status: 500,
      headers: {
        'Content-Type': 'application/json',
      },
    });
  }
}