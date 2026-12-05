'use client';

/**
 * The kit's PartnerLogos (Deepgram × AWS × Pipecat), with Deepgram as the inline wordmark instead
 * of the kit's <img>, so it can be Pure White. The partner logos stay the kit's files in /vdui/logos.
 */
import { PARTNERS, useKitStrings } from '@deepgram-devs/dg-brand-ui';

import { DeepgramWordmark } from '@/app/components/DeepgramWordmark';

const LOGOS = '/vdui/logos';

export function PartnerLogos() {
  const s = useKitStrings();
  const list = [PARTNERS.deepgram, PARTNERS.aws, PARTNERS.pipecat];
  return (
    <div className="flex items-center justify-center gap-3 sm:gap-6" role="group" aria-label={`${s.builtWith} ${list.map((p) => p.name).join(', ')}`}>
      <DeepgramWordmark className="h-8 w-auto" />
      {[PARTNERS.aws, PARTNERS.pipecat].map((partner) => (
        <span key={partner.name} className="contents">
          <span className="text-white/40" aria-hidden="true">
            ×
          </span>
          {/* eslint-disable-next-line @next/next/no-img-element */}
          <img src={`${LOGOS}/${partner.file}`} alt={partner.name} width={partner.width} height={partner.height} className={partner.className} />
        </span>
      ))}
    </div>
  );
}
