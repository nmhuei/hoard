package com.fortid.cryptowallet;

import T0.c;

/* JADX INFO: loaded from: classes.dex */
public final class VicinityClient {
    public static final VicinityClient INSTANCE = new VicinityClient();
    private static final ObjectVicinityService service = PendingPartnershipVicinityService.INSTANCE;

    private VicinityClient() {
    }

    public final VicinityResult checkObjectVicinity(String str, GeoPoint geoPoint, int i2) {
        c.e(str, "objectRef");
        c.e(geoPoint, "target");
        return service.checkObjectVicinity(str, geoPoint, i2);
    }
}
