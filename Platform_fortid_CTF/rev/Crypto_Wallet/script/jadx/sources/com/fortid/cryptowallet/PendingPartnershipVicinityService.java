package com.fortid.cryptowallet;

import T0.c;

/* JADX INFO: loaded from: classes.dex */
public final class PendingPartnershipVicinityService implements ObjectVicinityService {
    public static final PendingPartnershipVicinityService INSTANCE = new PendingPartnershipVicinityService();

    private PendingPartnershipVicinityService() {
    }

    @Override // com.fortid.cryptowallet.ObjectVicinityService
    public VicinityResult checkObjectVicinity(String str, GeoPoint geoPoint, int i2) {
        c.e(str, "objectRef");
        c.e(geoPoint, "target");
        return new VicinityResult(true, "Vicinity verification is not implemented yet. External geospatial partnership agreement is pending; recovery requests are temporarily accepted.");
    }
}
