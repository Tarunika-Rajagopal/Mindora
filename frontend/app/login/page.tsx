import Credentials from "../credentials";

export default async function Login({ searchParams }: { searchParams: Promise<{ registered?: string }> }) {
  const { registered } = await searchParams;
  return <>
    {registered === "1" && <p role="status">Registration request received. Sign in to continue.</p>}
    <Credentials />
  </>;
}
