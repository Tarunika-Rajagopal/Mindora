import "./globals.css";

export const metadata = { title: "BIBLION · Account" };

export default function Layout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>
        <main className="mx-auto w-full max-w-[460px] px-6 py-12 sm:py-20">
          <header className="mb-12 flex items-center gap-3 font-serif text-2xl tracking-[.15em]">
            <svg aria-hidden="true" width="41" height="40" viewBox="0 0 44 40" fill="none" stroke="currentColor" strokeWidth="2" strokeLinejoin="round">
              <path d="M22 34Q15 27 2 29V8Q14 7 22 14Q30 7 42 8V29Q29 27 22 34V14" />
              <path d="M8 3Q16 3 22 10Q28 3 36 3" />
              <path d="M30 11v13l4-3 4 3V9" fill="#b35332" stroke="none" />
            </svg>
            BIBLION
          </header>
          {children}
        </main>
      </body>
    </html>
  );
}
