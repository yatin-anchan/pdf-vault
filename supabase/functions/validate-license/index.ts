import { serve } from "https://deno.land/std/http/server.ts"
import { createClient } from "https://esm.sh/@supabase/supabase-js/"

serve(async (req) => {

  const body = await req.json()

  const { email, activation_code, device_id } = body

  const supabase = createClient(
    Deno.env.get("SUPABASE_URL")!,
    Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!
  )

  const { data, error } = await supabase
    .from("licenses")
    .select("*")
    .eq("email", email)
    .eq("activation_code", activation_code)
    .single()

  if (error || !data) {
    return Response.json({
      success: false,
      message: "Invalid license"
    })
  }

  if (data.device_id && data.device_id !== device_id) {

    return Response.json({
      success: false,
      message: "License already used on another device"
    })
  }

  if (!data.device_id) {

    await supabase
      .from("licenses")
      .update({
        device_id: device_id
      })
      .eq("id", data.id)
  }

  return Response.json({
    success: true
  })
})