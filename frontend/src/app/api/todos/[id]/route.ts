export const dynamic = 'force-dynamic';
import { NextRequest } from 'next/server';
import { cookies } from 'next/headers';

export async function PUT(request: NextRequest, { params }: { params: { id: string } }) {
  try {
    const { id } = params;  // Destructure the params
    const token = request.headers.get('authorization') || '';
    const body = await request.json();

    const backendResponse = await fetch(`${process.env.NEXT_PUBLIC_BACKEND_URL || 'http://localhost:8000'}/api/todos/${id}`, {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': token || '',
      },
      body: JSON.stringify(body),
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

    return new Response(JSON.stringify(data), {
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

export async function DELETE(request: NextRequest, { params }: { params: { id: string } }) {
  try {
    const { id } = params;  // Destructure the params
    const token = request.headers.get('authorization') || '';

    const backendResponse = await fetch(`${process.env.NEXT_PUBLIC_BACKEND_URL || 'http://localhost:8000'}/api/todos/${id}`, {
      method: 'DELETE',
      headers: {
        'Authorization': token || '',
      },
    });

    // Safely parse the response
    let data;
    try {
      if (backendResponse.status === 204) {
        data = { detail: "deleted" };
      } else {
        const text = await backendResponse.text();
        data = text ? JSON.parse(text) : { detail: "deleted" };
      }
    } catch (parseError) {
      return new Response(JSON.stringify({ detail: 'Invalid response from backend' }), {
        status: 500,
        headers: {
          'Content-Type': 'application/json',
        },
      });
    }

    return new Response(JSON.stringify(data), {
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