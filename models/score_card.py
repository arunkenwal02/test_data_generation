prediction = [0] * (51)

# ===== Tree 1 =====
prediction[1] = 0
if income is None or income < 81422.586:
    if feature_175 is None or feature_175 < 2.046153:
        if feature_16 is None or feature_16 < 2.5296874:
            if feature_156 is None or feature_156 < 0.08935625:
                if feature_156 < -2.4095016:
                    prediction[1] += 0.18113913
                else:
                    prediction[1] += -0.030365456
            else:
                if feature_92 < -2.138197:
                    prediction[1] += 0.33986932
                else:
                    prediction[1] += 0.011499881
        else:
            prediction[1] += 0.31016046
    else:
        if feature_12 is None or feature_12 < -0.010886328:
            if feature_125 < -0.3437965:
                prediction[1] += 0.06334842
            else:
                prediction[1] += 0.6013073
        else:
            if interest_rate < 15.384609:
                prediction[1] += -0.11764706
            else:
                prediction[1] += 0.11764707
else:
    if feature_41 is not None and feature_41 < -0.41206798:
        prediction[1] += 0.4985995
    else:
        if feature_4 < 0.19416934:
            prediction[1] += 0.16246499
        else:
            prediction[1] += -0.11764706

# ===== Tree 2 =====
prediction[2] = 0
if feature_139 is None or feature_139 < 1.6127468:
    if feature_65 is None or feature_65 < 2.016347:
        if feature_151 is not None and feature_151 < -2.3184938:
            if feature_166 < 0.315075:
                prediction[2] += 0.42618456
            else:
                prediction[2] += -0.053933624
        else:
            if feature_175 is None or feature_175 < 2.0181062:
                if feature_52 < -2.114803:
                    prediction[2] += 0.14053658
                else:
                    prediction[2] += -0.016183507
            else:
                if annual_spending < 22281.467:
                    prediction[2] += -0.0007112931
                else:
                    prediction[2] += 0.26863724
    else:
        if feature_36 is not None and feature_36 < 0.14692773:
            prediction[2] += 0.41266972
        else:
            if years_with_bank < 10.5:
                prediction[2] += 0.11437753
            else:
                prediction[2] += -0.1180006
else:
    if account_type in ('Credit', 'Loan', 'Savings'):
        if feature_139 < 1.6753603:
            prediction[2] += 0.24094698
        else:
            if feature_176 is not None and feature_176 < -0.86982733:
                prediction[2] += 0.15545584
            else:
                if feature_95 < -0.8576359:
                    prediction[2] += 0.07087853
                else:
                    prediction[2] += -0.117485024
    else:
        if account_type in ('Checking',):
            if feature_155 is not None and feature_155 < -0.41389883:
                prediction[2] += -0.1183299
            else:
                if feature_14 < -0.016823437:
                    prediction[2] += 0.6110867
                else:
                    prediction[2] += 0.24382696

# ===== Tree 3 =====
prediction[3] = 0
if feature_33 is not None and feature_33 < -1.491523:
    if feature_45 is not None and feature_45 < -1.3000969:
        prediction[3] += 0.08286156
    else:
        if feature_15 is not None and feature_15 < -1.4216549:
            prediction[3] += 0.045433644
        else:
            if feature_156 is None or feature_156 < 0.08208906:
                if feature_144 < 1.3856437:
                    prediction[3] += -0.116902225
                else:
                    prediction[3] += -0.116538495
            else:
                if feature_59 < 0.67395:
                    prediction[3] += -0.11739168
                else:
                    prediction[3] += -0.11870194
else:
    if feature_163 is not None and feature_163 < -1.4813578:
        if feature_147 is not None and feature_147 < -1.5484469:
            prediction[3] += 0.13073848
        else:
            if feature_27 is None or feature_27 < 1.4465305:
                if feature_33 < -0.9402375:
                    prediction[3] += 0.016777536
                else:
                    prediction[3] += -0.11744456
            else:
                prediction[3] += 0.10044486
    else:
        if feature_139 is None or feature_139 < 1.6068625:
            if feature_2 is None or feature_2 < 0.7997328:
                if feature_61 < 0.5164203:
                    prediction[3] += 0.009552867
                else:
                    prediction[3] += -0.045290053
            else:
                if employment_length < 28.0:
                    prediction[3] += 0.08551833
                else:
                    prediction[3] += -0.024968883
        else:
            if feature_42 is not None and feature_42 < -1.3699266:
                prediction[3] += 0.35868302
            else:
                if feature_139 < 1.6743625:
                    prediction[3] += 0.2745152
                else:
                    prediction[3] += 0.020111766

# ===== Tree 4 =====
prediction[4] = 0
if income is None or income < 81422.586:
    if feature_92 is not None and feature_92 < -2.551898:
        prediction[4] += 0.20663421
    else:
        if feature_79 is not None and feature_79 < -1.5884585:
            if feature_71 is not None and feature_71 < -1.138611:
                if feature_99 < -0.15141875:
                    prediction[4] += 0.120146565
                else:
                    prediction[4] += 0.5829026
            else:
                if feature_72 < -0.79410625:
                    prediction[4] += 0.23256932
                else:
                    prediction[4] += -0.03347034
        else:
            if feature_65 is None or feature_65 < 0.58190626:
                if feature_60 < -2.3652124:
                    prediction[4] += 0.2469745
                else:
                    prediction[4] += -0.026486328
            else:
                if feature_60 < -1.533725:
                    prediction[4] += 0.20744534
                else:
                    prediction[4] += 0.0138641475
else:
    if feature_41 is not None and feature_41 < -0.41206798:
        prediction[4] += 0.2945199
    else:
        if feature_46 < 0.234525:
            prediction[4] += -0.117939994
        else:
            prediction[4] += 0.14817347

# ===== Tree 5 =====
prediction[5] = 0
if feature_73 is None or feature_73 < 2.6931481:
    if feature_175 is None or feature_175 < 2.046153:
        if feature_164 is not None and feature_164 < -0.8475469:
            if feature_60 is not None and feature_60 < -1.585693:
                prediction[5] += 0.16649961
            else:
                if feature_137 < -0.8281875:
                    prediction[5] += 0.033786245
                else:
                    prediction[5] += -0.07884814
        else:
            if feature_65 is None or feature_65 < 1.9911813:
                if feature_163 < -1.4307562:
                    prediction[5] += -0.07172914
                else:
                    prediction[5] += 0.007297379
            else:
                if num_defaults < 0.5:
                    prediction[5] += 0.058920287
                else:
                    prediction[5] += 0.37489244
    else:
        if ﻿age is not None and ﻿age < 29.5:
            prediction[5] += 0.26711348
        else:
            if feature_112 is None or feature_112 < 0.3179703:
                if feature_92 < 0.089675:
                    prediction[5] += 0.010602138
                else:
                    prediction[5] += -0.12015182
            else:
                prediction[5] += 0.17440033
else:
    prediction[5] += 0.26305422

# ===== Tree 6 =====
prediction[6] = 0
if feature_33 is not None and feature_33 < -1.491523:
    if feature_168 is not None and feature_168 < -1.5597469:
        prediction[6] += 0.13712226
    else:
        if feature_98 is None or feature_98 < 1.2323451:
            if feature_138 is not None and feature_138 < -1.3364946:
                prediction[6] += -0.02866366
            else:
                if feature_45 < -1.2931437:
                    prediction[6] += -0.117873676
                else:
                    prediction[6] += -0.11537162
        else:
            prediction[6] += 0.04944469
else:
    if feature_156 is None or feature_156 < 0.002028125:
        if feature_2 is None or feature_2 < 0.7997328:
            if feature_64 is not None and feature_64 < -2.205:
                prediction[6] += 0.28553164
            else:
                if feature_146 < 1.9068625:
                    prediction[6] += -0.039501708
                else:
                    prediction[6] += 0.14064601
        else:
            if feature_23 is not None and feature_23 < -1.1738031:
                if feature_157 < 0.2845719:
                    prediction[6] += -0.05782841
                else:
                    prediction[6] += 0.40747473
            else:
                if feature_164 < 0.04893125:
                    prediction[6] += -0.05471329
                else:
                    prediction[6] += 0.090108335
    else:
        if feature_131 is not None and feature_131 < -0.7083492:
            if feature_28 is None or feature_28 < 1.544975:
                if feature_166 < -1.7556344:
                    prediction[6] += 0.23042494
                else:
                    prediction[6] += -0.057041675
            else:
                prediction[6] += 0.1922574
        else:
            if feature_88 is None or feature_88 < 1.31075:
                if feature_72 < 1.3069688:
                    prediction[6] += 0.038871434
                else:
                    prediction[6] += -0.085876204
            else:
                if feature_62 < 0.7781375:
                    prediction[6] += 0.060887817
                else:
                    prediction[6] += 0.36729777

# ===== Tree 7 =====
prediction[7] = 0
if feature_163 is not None and feature_163 < -1.4742724:
    if feature_147 is not None and feature_147 < -1.5484469:
        prediction[7] += 0.11100984
    else:
        if feature_27 is None or feature_27 < 1.5480441:
            if employment_length is not None and employment_length < 4.0:
                prediction[7] += -0.0026863
            else:
                if feature_101 < 1.3817781:
                    prediction[7] += -0.11426288
                else:
                    prediction[7] += -0.116436794
        else:
            prediction[7] += 0.10963813
else:
    if feature_116 is None or feature_116 < 2.3175097:
        if feature_139 is None or feature_139 < 1.6068625:
            if feature_136 is None or feature_136 < 0.66945:
                if feature_11 < -0.93962187:
                    prediction[7] += 0.054895885
                else:
                    prediction[7] += -0.0028086738
            else:
                if feature_127 < -1.6976594:
                    prediction[7] += 0.2388614
                else:
                    prediction[7] += -0.047585726
        else:
            if feature_129 is None or feature_129 < 0.9210375:
                if feature_165 < -0.8197828:
                    prediction[7] += 0.16309276
                else:
                    prediction[7] += -0.011476571
            else:
                prediction[7] += 0.26196203
    else:
        if feature_166 < -0.45283595:
            prediction[7] += 0.47566122
        else:
            prediction[7] += -0.024196783

# ===== Tree 8 =====
prediction[8] = 0
if feature_60 is not None and feature_60 < -2.3229885:
    prediction[8] += 0.15713178
else:
    if feature_105 is None or feature_105 < 0.061565626:
        if feature_73 is None or feature_73 < 2.2822883:
            if feature_61 is None or feature_61 < 0.4359961:
                if feature_121 < -1.9556:
                    prediction[8] += 0.18421414
                else:
                    prediction[8] += -0.007136751
            else:
                if feature_145 < -1.5432563:
                    prediction[8] += 0.08061405
                else:
                    prediction[8] += -0.0702284
        else:
            prediction[8] += 0.22777732
    else:
        if feature_2 is None or feature_2 < 1.7168562:
            if feature_31 is not None and feature_31 < -2.0456688:
                if feature_94 < -0.073501565:
                    prediction[8] += 0.45861977
                else:
                    prediction[8] += -0.052641876
            else:
                if feature_150 < -0.1079875:
                    prediction[8] += -0.02934079
                else:
                    prediction[8] += 0.031207982
        else:
            if feature_47 is not None and feature_47 < -0.70098126:
                prediction[8] += -0.117671214
            else:
                if loan_amount < 13621.1045:
                    prediction[8] += -0.04847465
                else:
                    prediction[8] += 0.3561164

# ===== Tree 9 =====
prediction[9] = 0
if feature_13 is not None and feature_13 < -2.5408385:
    prediction[9] += 0.19374037
else:
    if feature_16 is None or feature_16 < 2.5296874:
        if feature_156 is None or feature_156 < 0.002028125:
            if annual_spending is not None and annual_spending < 11818.695:
                if feature_47 < 1.07165:
                    prediction[9] += 0.0254363
                else:
                    prediction[9] += 0.33526847
            else:
                if feature_64 < -2.3129563:
                    prediction[9] += 0.21874684
                else:
                    prediction[9] += -0.030935522
        else:
            if feature_124 is None or feature_124 < 2.0438063:
                if loan_amount < 26296.44:
                    prediction[9] += 0.008387752
                else:
                    prediction[9] += 0.28869945
            else:
                if feature_109 < 0.53012186:
                    prediction[9] += -0.04129877
                else:
                    prediction[9] += 0.39615878
    else:
        prediction[9] += 0.17904586

# ===== Tree 10 =====
prediction[10] = 0
if income is None or income < 81422.586:
    if feature_41 is None or feature_41 < 2.557367:
        if feature_92 is not None and feature_92 < -2.551898:
            prediction[10] += 0.15004142
        else:
            if feature_65 is None or feature_65 < 0.58190626:
                if feature_79 < -1.61245:
                    prediction[10] += 0.07657233
                else:
                    prediction[10] += -0.02324167
            else:
                if feature_99 < -0.9041375:
                    prediction[10] += 0.091811486
                else:
                    prediction[10] += 0.0027826885
    else:
        prediction[10] += 0.20945333
else:
    if feature_91 is None or feature_91 < 0.68774873:
        if feature_112 is not None and feature_112 < -0.74041796:
            prediction[10] += 0.18838625
        else:
            if closed_accounts < 1.5:
                prediction[10] += 0.013172331
            else:
                prediction[10] += -0.12374135
    else:
        prediction[10] += 0.26898968

# ===== Tree 11 =====
prediction[11] = 0
if feature_33 is not None and feature_33 < -1.491523:
    if feature_22 is None or feature_22 < 1.5197238:
        if feature_170 is not None and feature_170 < -1.1022258:
            if feature_141 < 0.18583554:
                prediction[11] += -0.11365438
            else:
                prediction[11] += 0.15364549
        else:
            if avg_transaction_amount is None or avg_transaction_amount < 161.94203:
                if employment_length < 16.0:
                    prediction[11] += -0.1145815
                else:
                    prediction[11] += -0.11304273
            else:
                prediction[11] += -0.11590448
    else:
        prediction[11] += 0.13960892
else:
    if feature_142 is None or feature_142 < 2.2971833:
        if feature_168 is not None and feature_168 < -1.47975:
            if feature_145 is not None and feature_145 < -1.505216:
                prediction[11] += 0.13221976
            else:
                if feature_176 < 1.6078156:
                    prediction[11] += -0.096023135
                else:
                    prediction[11] += 0.11369088
        else:
            if feature_156 is not None and feature_156 < -0.55105:
                if feature_46 < -0.9326016:
                    prediction[11] += 0.064328164
                else:
                    prediction[11] += -0.03881835
            else:
                if feature_50 < 2.2053797:
                    prediction[11] += 0.014148745
                else:
                    prediction[11] += 0.22901542
    else:
        if feature_89 < -0.10976211:
            prediction[11] += -0.0571261
        else:
            prediction[11] += 0.29821992

# ===== Tree 12 =====
prediction[12] = 0
if feature_24 is not None and feature_24 < -2.2658312:
    if feature_25 < 0.29436076:
        prediction[12] += -0.034294117
    else:
        prediction[12] += 0.42451653
else:
    if feature_151 is not None and feature_151 < -2.3184938:
        if feature_31 < 0.046897657:
            prediction[12] += 0.24419011
        else:
            prediction[12] += -0.0626154
    else:
        if feature_92 is None or feature_92 < 0.61981094:
            if feature_7 is None or feature_7 < 0.2493:
                if feature_123 < 1.7450407:
                    prediction[12] += -0.037996575
                else:
                    prediction[12] += 0.10575175
            else:
                if feature_42 < 1.401961:
                    prediction[12] += -0.0005445361
                else:
                    prediction[12] += 0.10682287
        else:
            if feature_143 is None or feature_143 < 0.5670437:
                if feature_150 < 1.4830906:
                    prediction[12] += -0.019030917
                else:
                    prediction[12] += 0.15823428
            else:
                if feature_157 < 0.3902203:
                    prediction[12] += 0.16871051
                else:
                    prediction[12] += -0.038610067

# ===== Tree 13 =====
prediction[13] = 0
if feature_107 is None or feature_107 < 1.9418234:
    if feature_139 is not None and feature_139 < -1.0175687:
        if feature_121 is not None and feature_121 < -0.64768904:
            if feature_45 is not None and feature_45 < -1.3201922:
                prediction[13] += 0.29535216
            else:
                if feature_65 < 0.7553422:
                    prediction[13] += -0.04412074
                else:
                    prediction[13] += 0.19646427
        else:
            if feature_124 is not None and feature_124 < -0.99239844:
                if feature_43 < -0.6655422:
                    prediction[13] += 0.24237852
                else:
                    prediction[13] += -0.06475145
            else:
                if feature_55 < 1.2173328:
                    prediction[13] += -0.10589976
                else:
                    prediction[13] += 0.020171303
    else:
        if feature_60 is not None and feature_60 < -2.0274208:
            if feature_156 < 0.13725078:
                prediction[13] += -0.013816132
            else:
                prediction[13] += 0.28195277
        else:
            if feature_24 is not None and feature_24 < -2.2671564:
                if feature_125 < 0.5579406:
                    prediction[13] += 0.3240932
                else:
                    prediction[13] += -0.05134919
            else:
                if feature_151 < -2.3184938:
                    prediction[13] += 0.14171891
                else:
                    prediction[13] += -0.0032051543
else:
    if feature_26 is not None and feature_26 < -0.20212813:
        if feature_112 < 0.5915453:
            prediction[13] += 0.4228822
        else:
            prediction[13] += 0.06862974
    else:
        if feature_55 is None or feature_55 < 0.37523183:
            if feature_147 < 0.45159376:
                prediction[13] += -0.11440043
            else:
                prediction[13] += -0.11901091
        else:
            prediction[13] += 0.14657448

# ===== Tree 14 =====
prediction[14] = 0
if feature_63 is None or feature_63 < 0.5422957:
    if feature_13 is not None and feature_13 < -2.561497:
        prediction[14] += 0.29303163
    else:
        if feature_26 is not None and feature_26 < -2.4112692:
            prediction[14] += 0.2312989
        else:
            if feature_165 is None or feature_165 < 2.317039:
                if feature_52 < -2.1312625:
                    prediction[14] += 0.1291016
                else:
                    prediction[14] += -0.019566482
            else:
                prediction[14] += 0.2052613
else:
    if feature_9 is None or feature_9 < 1.709635:
        if feature_91 is None or feature_91 < 1.474675:
            if feature_97 is None or feature_97 < 0.17638125:
                if feature_98 < 1.6215125:
                    prediction[14] += 0.018282633
                else:
                    prediction[14] += 0.20539097
            else:
                if feature_59 < 0.99038124:
                    prediction[14] += -0.06589393
                else:
                    prediction[14] += 0.08805752
        else:
            if feature_160 is not None and feature_160 < -0.7845875:
                prediction[14] += 0.46782637
            else:
                if feature_153 < 0.057534374:
                    prediction[14] += -0.051296588
                else:
                    prediction[14] += 0.22704396
    else:
        if feature_77 is None or feature_77 < -0.3525162:
            if feature_29 < 0.052921876:
                prediction[14] += 0.45967147
            else:
                prediction[14] += 0.14068598
        else:
            prediction[14] += -0.06485695

# ===== Tree 15 =====
prediction[15] = 0
if feature_166 is None or feature_166 < 0.56495076:
    if feature_65 is not None and feature_65 < -2.5323398:
        prediction[15] += 0.25220948
    else:
        if feature_105 is None or feature_105 < 0.061565626:
            if feature_128 is not None and feature_128 < -0.7114578:
                if feature_82 < 1.5979953:
                    prediction[15] += -0.08596897
                else:
                    prediction[15] += 0.16477738
            else:
                if feature_104 < 1.8036656:
                    prediction[15] += -0.0028569736
                else:
                    prediction[15] += 0.1405406
        else:
            if feature_2 is None or feature_2 < 1.7168562:
                if feature_31 < -2.0456688:
                    prediction[15] += 0.18286328
                else:
                    prediction[15] += 0.016497893
            else:
                if feature_127 < -0.2152453:
                    prediction[15] += 0.30406606
                else:
                    prediction[15] += 0.059926234
else:
    if feature_125 is not None and feature_125 < -1.5826143:
        if feature_41 is None or feature_41 < 0.26504648:
            if feature_118 < -0.37009063:
                prediction[15] += 0.13990444
            else:
                prediction[15] += -0.114425994
        else:
            prediction[15] += 0.35874873
    else:
        if feature_91 is None or feature_91 < 1.3784504:
            if feature_103 is not None and feature_103 < -0.50781876:
                if feature_63 < -1.5549282:
                    prediction[15] += 0.03564289
                else:
                    prediction[15] += -0.103533864
            else:
                if feature_52 < -2.14915:
                    prediction[15] += 0.20224905
                else:
                    prediction[15] += -0.02728909
        else:
            if feature_140 is not None and feature_140 < -0.13429688:
                if feature_90 < -0.26491874:
                    prediction[15] += 0.042549066
                else:
                    prediction[15] += 0.3997689
            else:
                if feature_8 < -0.5475938:
                    prediction[15] += 0.11121842
                else:
                    prediction[15] += -0.11755816

# ===== Tree 16 =====
prediction[16] = 0
if feature_65 is None or feature_65 < 2.0226383:
    if feature_60 is not None and feature_60 < -2.3262365:
        prediction[16] += 0.12981126
    else:
        if savings_balance is None or savings_balance < 10375.226:
            if feature_154 is not None and feature_154 < -0.32137188:
                if feature_24 < -1.0929234:
                    prediction[16] += 0.036588084
                else:
                    prediction[16] += -0.07198849
            else:
                if feature_116 < 2.2874813:
                    prediction[16] += -0.0024331477
                else:
                    prediction[16] += 0.24507922
        else:
            if feature_156 is not None and feature_156 < -2.41405:
                prediction[16] += 0.25487372
            else:
                if feature_41 < -0.0044984375:
                    prediction[16] += -0.019620499
                else:
                    prediction[16] += 0.03817367
else:
    if feature_36 is not None and feature_36 < 0.17979981:
        prediction[16] += 0.21332112
    else:
        if feature_71 < 0.06774453:
            prediction[16] += -0.11923956
        else:
            prediction[16] += 0.08140597

# ===== Tree 17 =====
prediction[17] = 0
if feature_113 is not None and feature_113 < -1.9882243:
    if feature_97 is None or feature_97 < 0.8051902:
        if feature_42 is not None and feature_42 < -0.13031836:
            if feature_99 < 0.07100625:
                prediction[17] += -0.11214083
            else:
                prediction[17] += -0.11519225
        else:
            if feature_51 < 0.11806875:
                prediction[17] += -0.11595181
            else:
                prediction[17] += -0.12059336
    else:
        prediction[17] += -0.04403076
else:
    if feature_88 is None or feature_88 < 1.4467727:
        if feature_102 is None or feature_102 < 1.4684024:
            if feature_31 is not None and feature_31 < -2.0419562:
                if feature_94 < -0.24510625:
                    prediction[17] += 0.2124292
                else:
                    prediction[17] += -0.01844369
            else:
                if feature_142 < 2.2772624:
                    prediction[17] += -0.012319395
                else:
                    prediction[17] += 0.10644839
        else:
            if feature_25 is None or feature_25 < 0.93430936:
                if feature_142 < 1.1845797:
                    prediction[17] += -0.03115603
                else:
                    prediction[17] += 0.23540226
            else:
                if feature_90 < -0.0968375:
                    prediction[17] += 0.40269372
                else:
                    prediction[17] += 0.12576546
    else:
        if feature_106 is not None and feature_106 < -1.4243457:
            prediction[17] += 0.335104
        else:
            if feature_66 is not None and feature_66 < -1.2476718:
                prediction[17] += 0.2124391
            else:
                if feature_90 < 0.43410155:
                    prediction[17] += 0.05620413
                else:
                    prediction[17] += -0.08864563

# ===== Tree 18 =====
prediction[18] = 0
if feature_139 is None or feature_139 < 0.35349062:
    if feature_56 is None or feature_56 < 1.7795831:
        if feature_175 is None or feature_175 < 1.7786024:
            if feature_149 is None or feature_149 < 2.2129188:
                if feature_63 < -1.1116172:
                    prediction[18] += 0.029613849
                else:
                    prediction[18] += -0.036068346
            else:
                if feature_161 < 0.6274656:
                    prediction[18] += 0.35460532
                else:
                    prediction[18] += -0.046770614
        else:
            if feature_25 is None or feature_25 < 1.0383172:
                if feature_162 < -0.0021328125:
                    prediction[18] += -0.11619198
                else:
                    prediction[18] += 0.12840118
            else:
                prediction[18] += 0.26600847
    else:
        if feature_176 is None or feature_176 < 0.46110624:
            if loan_amount is None or loan_amount < 19090.838:
                if feature_48 < 0.50894064:
                    prediction[18] += -0.11717682
                else:
                    prediction[18] += 0.09912092
            else:
                prediction[18] += 0.20622514
        else:
            prediction[18] += 0.31864065
else:
    if feature_21 is None or feature_21 < 1.5547144:
        if feature_11 is not None and feature_11 < -1.3095211:
            if feature_141 is not None and feature_141 < -0.70550704:
                prediction[18] += 0.32261452
            else:
                if feature_47 < 0.57275623:
                    prediction[18] += -0.03956594
                else:
                    prediction[18] += 0.19644587
        else:
            if feature_147 is not None and feature_147 < -1.5185641:
                if feature_11 < -0.12717968:
                    prediction[18] += 0.28891635
                else:
                    prediction[18] += -0.0011019357
            else:
                if feature_63 < 0.44570312:
                    prediction[18] += -0.036408577
                else:
                    prediction[18] += 0.03874714
    else:
        if feature_8 is None or feature_8 < 0.5066131:
            if feature_168 is not None and feature_168 < -1.104:
                prediction[18] += 0.20427123
            else:
                if feature_51 < 0.6960313:
                    prediction[18] += -0.11807486
                else:
                    prediction[18] += 0.014267848
        else:
            if feature_103 < 0.42757735:
                prediction[18] += 0.43075904
            else:
                prediction[18] += -0.028373655

# ===== Tree 19 =====
prediction[19] = 0
if feature_160 is not None and feature_160 < -1.2786533:
    if feature_150 is None or feature_150 < 1.3430133:
        if feature_101 is None or feature_101 < 1.5506028:
            if feature_50 is not None and feature_50 < -1.2049093:
                if feature_48 < -0.07296015:
                    prediction[19] += -0.115412205
                else:
                    prediction[19] += 0.14260463
            else:
                if feature_129 < 1.4952126:
                    prediction[19] += -0.10702343
                else:
                    prediction[19] += 0.041308723
        else:
            prediction[19] += 0.12604429
    else:
        if feature_156 < -0.21627188:
            prediction[19] += -0.062497124
        else:
            prediction[19] += 0.25388107
else:
    if feature_73 is None or feature_73 < 2.6931481:
        if feature_52 is not None and feature_52 < -1.678368:
            if feature_2 is not None and feature_2 < -0.9805656:
                prediction[19] += 0.29052916
            else:
                if feature_17 < -0.7882:
                    prediction[19] += 0.1621814
                else:
                    prediction[19] += -0.041308854
        else:
            if feature_2 is None or feature_2 < 0.7997328:
                if feature_137 < 0.7413266:
                    prediction[19] += -0.021363245
                else:
                    prediction[19] += 0.028558942
            else:
                if feature_148 < -1.8909453:
                    prediction[19] += 0.27413705
                else:
                    prediction[19] += 0.0233629
    else:
        prediction[19] += 0.18586513

# ===== Tree 20 =====
prediction[20] = 0
if feature_98 is not None and feature_98 < -0.15088974:
    if feature_66 is not None and feature_66 < -2.2420561:
        prediction[20] += 0.28136212
    else:
        if feature_100 is None or feature_100 < 1.5956899:
            if feature_38 is None or feature_38 < 0.32838514:
                if feature_150 < 1.0765188:
                    prediction[20] += -0.018901246
                else:
                    prediction[20] += 0.0672155
            else:
                if feature_69 < -2.0177689:
                    prediction[20] += 0.14429823
                else:
                    prediction[20] += -0.073709875
        else:
            if income is not None and income < 46219.027:
                prediction[20] += 0.27009293
            else:
                if feature_37 < 0.23175:
                    prediction[20] += -0.11572251
                else:
                    prediction[20] += 0.097975336
else:
    if loan_amount is None or loan_amount < 26322.4:
        if feature_16 is None or feature_16 < 2.3197076:
            if feature_174 is None or feature_174 < 2.077189:
                if feature_25 < -0.7002625:
                    prediction[20] += 0.046934254
                else:
                    prediction[20] += -0.0102331955
            else:
                if feature_149 < 0.31284374:
                    prediction[20] += 0.2821084
                else:
                    prediction[20] += -0.11535082
        else:
            prediction[20] += 0.17588994
    else:
        prediction[20] += 0.19804783

# ===== Tree 21 =====
prediction[21] = 0
if feature_56 is not None and feature_56 < -1.9218853:
    if years_with_bank is None or years_with_bank < 16.5:
        if feature_85 is None or feature_85 < 0.3944742:
            if feature_105 < 0.35111758:
                prediction[21] += -0.113778524
            else:
                prediction[21] += -0.11874556
        else:
            prediction[21] += 0.1008591
    else:
        if feature_109 < -0.0696375:
            prediction[21] += -0.02484449
        else:
            prediction[21] += 0.4217754
else:
    if feature_89 is None or feature_89 < 0.45153478:
        if feature_41 is None or feature_41 < 2.5610812:
            if income is None or income < 82339.04:
                if feature_29 < -1.3463:
                    prediction[21] += -0.077291586
                else:
                    prediction[21] += 0.007598543
            else:
                if feature_31 < -0.71731716:
                    prediction[21] += 0.021905556
                else:
                    prediction[21] += 0.20856766
        else:
            prediction[21] += 0.2456385
    else:
        if feature_69 is not None and feature_69 < -1.6484852:
            if feature_42 is None or feature_42 < 0.5707371:
                if feature_63 < 0.26766095:
                    prediction[21] += -0.11642914
                else:
                    prediction[21] += 0.12656261
            else:
                prediction[21] += 0.3018055
        else:
            if feature_66 is not None and feature_66 < -0.823275:
                if feature_146 < 0.11834375:
                    prediction[21] += -0.04380454
                else:
                    prediction[21] += 0.10079948
            else:
                if feature_133 < 1.6508375:
                    prediction[21] += -0.05957239
                else:
                    prediction[21] += 0.080606185

# ===== Tree 22 =====
prediction[22] = 0
if feature_164 is not None and feature_164 < -0.8273288:
    if feature_87 is None or feature_87 < 1.7210221:
        if feature_73 is None or feature_73 < 1.6135035:
            if feature_171 is not None and feature_171 < -1.966486:
                prediction[22] += 0.11984399
            else:
                if feature_159 < 0.7643625:
                    prediction[22] += -0.07284191
                else:
                    prediction[22] += -0.000106391664
        else:
            if feature_7 < -0.15993945:
                prediction[22] += -0.11483731
            else:
                prediction[22] += 0.216847
    else:
        prediction[22] += 0.1374934
else:
    if feature_65 is None or feature_65 < 2.0100555:
        if feature_104 is None or feature_104 < 1.6703407:
            if feature_91 is None or feature_91 < 2.283075:
                if feature_37 < 0.21791093:
                    prediction[22] += 0.013373528
                else:
                    prediction[22] += -0.024769906
            else:
                prediction[22] += 0.18259291
        else:
            if feature_88 is None or feature_88 < 1.0140066:
                if feature_47 < 1.0657195:
                    prediction[22] += -0.015348993
                else:
                    prediction[22] += 0.25378266
            else:
                prediction[22] += 0.2451478
    else:
        if feature_36 < 0.14313456:
            prediction[22] += 0.24448952
        else:
            prediction[22] += -0.00723288

# ===== Tree 23 =====
prediction[23] = 0
if feature_176 is None or feature_176 < 2.6464612:
    if feature_20 is not None and feature_20 < -0.38954142:
        if feature_104 is None or feature_104 < 1.85885:
            if feature_56 is not None and feature_56 < -1.1175883:
                if feature_71 < 0.76208514:
                    prediction[23] += 0.010787906
                else:
                    prediction[23] += 0.24838383
            else:
                if feature_154 < -1.9170406:
                    prediction[23] += 0.120460294
                else:
                    prediction[23] += -0.04680808
        else:
            if feature_101 < 0.33751407:
                prediction[23] += -0.021871222
            else:
                prediction[23] += 0.23633398
    else:
        if feature_27 is not None and feature_27 < -2.440732:
            prediction[23] += 0.2311472
        else:
            if feature_56 is not None and feature_56 < -0.5439664:
                if feature_87 < 1.6584828:
                    prediction[23] += -0.039468978
                else:
                    prediction[23] += 0.1117028
            else:
                if feature_142 < 2.2772624:
                    prediction[23] += 0.015436983
                else:
                    prediction[23] += 0.1688666
else:
    prediction[23] += 0.18156777

# ===== Tree 24 =====
prediction[24] = 0
if feature_163 is not None and feature_163 < -1.5238705:
    if feature_92 is None or feature_92 < 0.5646508:
        if feature_52 is not None and feature_52 < -1.29428:
            prediction[24] += -0.11632682
        else:
            if feature_24 is not None and feature_24 < -0.3433289:
                if feature_18 < 0.62876403:
                    prediction[24] += -0.10953482
                else:
                    prediction[24] += -0.11154545
            else:
                if feature_38 < -0.0550125:
                    prediction[24] += -0.11433961
                else:
                    prediction[24] += -0.1111819
    else:
        if feature_80 is not None and feature_80 < -0.5733699:
            prediction[24] += 0.17212759
        else:
            if feature_36 is None or feature_36 < 0.35529375:
                if checking_balance < 2633.8062:
                    prediction[24] += -0.11732965
                else:
                    prediction[24] += -0.11065761
            else:
                prediction[24] += 0.036426064
else:
    if feature_101 is None or feature_101 < 0.13274765:
        if feature_152 is not None and feature_152 < -0.63450235:
            if feature_167 is None or feature_167 < 0.8628078:
                if feature_134 < 1.5725875:
                    prediction[24] += -0.06773148
                else:
                    prediction[24] += 0.18678106
            else:
                if feature_42 < 1.121989:
                    prediction[24] += 0.007206307
                else:
                    prediction[24] += 0.26101896
        else:
            if feature_149 is not None and feature_149 < -2.2580688:
                prediction[24] += 0.23481014
            else:
                if feature_63 < -1.0845687:
                    prediction[24] += 0.08893148
                else:
                    prediction[24] += 0.014094418
    else:
        if feature_86 is not None and feature_86 < -1.2434125:
            if feature_63 is not None and feature_63 < -1.5528938:
                prediction[24] += 0.32812247
            else:
                if feature_134 < -0.82395:
                    prediction[24] += 0.19036484
                else:
                    prediction[24] += -0.015643112
        else:
            if feature_172 is None or feature_172 < 1.9077675:
                if feature_150 < 1.5891625:
                    prediction[24] += -0.033277806
                else:
                    prediction[24] += 0.083572835
            else:
                prediction[24] += 0.1576261

# ===== Tree 25 =====
prediction[25] = 0
if feature_65 is None or feature_65 < 0.57561487:
    if feature_18 is None or feature_18 < 0.14341953:
        if feature_154 is not None and feature_154 < -1.7033532:
            if feature_93 is None or feature_93 < -0.30731875:
                if feature_154 < -2.1443017:
                    prediction[25] += 0.08073672
                else:
                    prediction[25] += -0.114671476
            else:
                if feature_66 < 0.282825:
                    prediction[25] += 0.30128965
                else:
                    prediction[25] += 0.056435484
        else:
            if feature_86 is not None and feature_86 < -1.132661:
                if feature_169 < 0.38464376:
                    prediction[25] += -0.0055500977
                else:
                    prediction[25] += 0.19233638
            else:
                if feature_33 < 2.174347:
                    prediction[25] += -0.011953222
                else:
                    prediction[25] += 0.16185728
    else:
        if feature_76 is not None and feature_76 < -1.985634:
            prediction[25] += 0.1808987
        else:
            if feature_11 is not None and feature_11 < -1.9617656:
                prediction[25] += 0.11978104
            else:
                if feature_153 < 2.3091874:
                    prediction[25] += -0.048067894
                else:
                    prediction[25] += 0.15407284
else:
    if feature_60 is not None and feature_60 < -1.514237:
        if feature_33 is not None and feature_33 < -0.104239844:
            prediction[25] += -0.08426621
        else:
            if feature_11 is not None and feature_11 < -0.8045969:
                prediction[25] += 0.0028175418
            else:
                if num_transactions < 30.0:
                    prediction[25] += 0.16954242
                else:
                    prediction[25] += 0.3653968
    else:
        if feature_127 is not None and feature_127 < -2.043824:
            prediction[25] += 0.1890065
        else:
            if feature_40 is not None and feature_40 < -2.1903257:
                prediction[25] += 0.19443184
            else:
                if feature_90 < 1.4218297:
                    prediction[25] += -0.009287099
                else:
                    prediction[25] += 0.08510543

# ===== Tree 26 =====
prediction[26] = 0
if feature_50 is None or feature_50 < 2.2807307:
    if feature_131 is not None and feature_131 < -0.8312256:
        if feature_137 is None or feature_137 < 1.3094339:
            if feature_63 is not None and feature_63 < -1.8307126:
                prediction[26] += 0.12569468
            else:
                if feature_171 < -1.5723718:
                    prediction[26] += 0.09101301
                else:
                    prediction[26] += -0.06410753
        else:
            if feature_93 is None or feature_93 < 0.45867032:
                if annual_spending < 25610.594:
                    prediction[26] += -0.09060918
                else:
                    prediction[26] += 0.22385368
            else:
                prediction[26] += 0.26729444
    else:
        if feature_13 is not None and feature_13 < -1.9279727:
            if feature_109 is not None and feature_109 < -0.14325:
                if feature_38 < 0.031164844:
                    prediction[26] += 0.35229427
                else:
                    prediction[26] += 0.075324655
            else:
                if feature_32 < -0.3824375:
                    prediction[26] += 0.13140176
                else:
                    prediction[26] += -0.11728117
        else:
            if feature_107 is None or feature_107 < 1.934968:
                if feature_56 < -1.9368954:
                    prediction[26] += 0.100543946
                else:
                    prediction[26] += -0.0042922003
            else:
                if feature_26 < -0.20212813:
                    prediction[26] += 0.20503342
                else:
                    prediction[26] += 0.007980537
else:
    if feature_75 < 0.027815625:
        prediction[26] += 0.27644145
    else:
        prediction[26] += -0.03829882

# ===== Tree 27 =====
prediction[27] = 0
if feature_160 is not None and feature_160 < -1.316387:
    if feature_13 is not None and feature_13 < -1.2255871:
        if feature_91 < 0.08311289:
            prediction[27] += -0.07264164
        else:
            prediction[27] += 0.20470797
    else:
        if feature_112 is not None and feature_112 < -1.4172297:
            prediction[27] += 0.074883945
        else:
            if feature_50 is not None and feature_50 < -1.2002:
                if feature_45 < 0.34368125:
                    prediction[27] += -0.114943154
                else:
                    prediction[27] += 0.13878961
            else:
                if feature_31 < 1.3574601:
                    prediction[27] += -0.11473645
                else:
                    prediction[27] += 0.027423453
else:
    if feature_136 is None or feature_136 < 0.6429625:
        if debt_to_income_ratio is not None and debt_to_income_ratio < 0.10527344:
            prediction[27] += 0.18350962
        else:
            if feature_52 is not None and feature_52 < -2.114803:
                if feature_38 < 0.23891719:
                    prediction[27] += 0.21668373
                else:
                    prediction[27] += -0.12051784
            else:
                if feature_143 < 0.21409844:
                    prediction[27] += -0.00872825
                else:
                    prediction[27] += 0.029279068
    else:
        if feature_145 is None or feature_145 < 2.1131537:
            if num_transactions is None or num_transactions < 36.5:
                if feature_130 < -1.9103688:
                    prediction[27] += 0.116851844
                else:
                    prediction[27] += -0.052520998
            else:
                if feature_85 < 1.323125:
                    prediction[27] += 0.009034778
                else:
                    prediction[27] += 0.29050392
        else:
            prediction[27] += 0.225675

# ===== Tree 28 =====
prediction[28] = 0
if feature_164 is not None and feature_164 < -0.8273288:
    if feature_137 is not None and feature_137 < -1.9639468:
        prediction[28] += 0.15066187
    else:
        if feature_60 is not None and feature_60 < -1.557248:
            if feature_165 < -0.65279686:
                prediction[28] += -0.118098505
            else:
                prediction[28] += 0.2054706
        else:
            if feature_63 is None or feature_63 < 0.5238133:
                if feature_78 < 1.9837704:
                    prediction[28] += -0.07675601
                else:
                    prediction[28] += 0.10537698
            else:
                if feature_167 < -1.4997344:
                    prediction[28] += 0.1752922
                else:
                    prediction[28] += -0.01122743
else:
    if feature_65 is None or feature_65 < 2.0100555:
        if checking_balance is None or checking_balance < 5397.7075:
            if feature_98 is not None and feature_98 < -0.15795:
                if feature_100 < 1.5850515:
                    prediction[28] += -0.023633985
                else:
                    prediction[28] += 0.1089243
            else:
                if feature_18 < 0.14619844:
                    prediction[28] += 0.03575203
                else:
                    prediction[28] += -0.012443912
        else:
            prediction[28] += 0.15971512
    else:
        if feature_36 < 0.14313456:
            prediction[28] += 0.20210686
        else:
            prediction[28] += -0.013914112

# ===== Tree 29 =====
prediction[29] = 0
if feature_73 is not None and feature_73 < -0.91250056:
    if feature_141 is None or feature_141 < 1.2336609:
        if feature_172 is None or feature_172 < 1.8841289:
            if feature_12 is None or feature_12 < 1.1153883:
                if feature_109 < -1.014275:
                    prediction[29] += 0.012434533
                else:
                    prediction[29] += -0.09959072
            else:
                if feature_174 < -1.2904218:
                    prediction[29] += 0.26376942
                else:
                    prediction[29] += -0.04192697
        else:
            prediction[29] += 0.1358154
    else:
        if feature_81 is not None and feature_81 < -0.20578477:
            prediction[29] += 0.240433
        else:
            if feature_83 < -0.15068907:
                prediction[29] += 0.1593382
            else:
                prediction[29] += -0.1132705
else:
    if feature_80 is not None and feature_80 < -0.49995938:
        if feature_31 is None or feature_31 < 1.1796848:
            if feature_56 is None or feature_56 < 1.9685172:
                if feature_24 < 1.162839:
                    prediction[29] += -0.009154155
                else:
                    prediction[29] += 0.09296739
            else:
                prediction[29] += 0.20877962
        else:
            if feature_126 is None or feature_126 < 0.4522344:
                if feature_65 < 0.34396094:
                    prediction[29] += -0.0012798904
                else:
                    prediction[29] += 0.2255305
            else:
                prediction[29] += 0.2791865
    else:
        if feature_29 is None or feature_29 < 1.8556312:
            if feature_47 is not None and feature_47 < -1.3778547:
                if feature_102 < 1.3488032:
                    prediction[29] += -0.114374116
                else:
                    prediction[29] += 0.030809073
            else:
                if feature_83 < 0.5696625:
                    prediction[29] += 0.010161028
                else:
                    prediction[29] += -0.03745951
        else:
            if feature_97 is None or feature_97 < 0.9105203:
                if feature_140 < -0.23610938:
                    prediction[29] += 0.16138376
                else:
                    prediction[29] += -0.07565263
            else:
                prediction[29] += 0.2628061

# ===== Tree 30 =====
prediction[30] = 0
if feature_26 is not None and feature_26 < -2.4171793:
    prediction[30] += 0.1198448
else:
    if feature_41 is None or feature_41 < 2.6665375:
        if feature_113 is not None and feature_113 < -1.933725:
            if feature_20 is not None and feature_20 < -0.58755314:
                prediction[30] += -0.034092717
            else:
                if feature_65 < 1.1009797:
                    prediction[30] += -0.11235852
                else:
                    prediction[30] += -0.11687785
        else:
            if feature_61 is None or feature_61 < 0.5164203:
                if feature_112 < 0.4481375:
                    prediction[30] += -0.0052548465
                else:
                    prediction[30] += 0.030747905
            else:
                if feature_7 < -1.8562235:
                    prediction[30] += 0.1661677
                else:
                    prediction[30] += -0.026735017
    else:
        prediction[30] += 0.15109083

# ===== Tree 31 =====
prediction[31] = 0
if feature_33 is not None and feature_33 < -1.491523:
    if feature_45 is not None and feature_45 < -1.3000969:
        prediction[31] += 0.08751512
    else:
        if feature_15 is not None and feature_15 < -1.4216549:
            prediction[31] += 0.06747347
        else:
            if feature_26 is not None and feature_26 < -1.4360266:
                prediction[31] += -0.11383404
            else:
                if feature_112 < 0.9591922:
                    prediction[31] += -0.110051
                else:
                    prediction[31] += -0.11230369
else:
    if feature_2 is None or feature_2 < 0.8132199:
        if feature_156 is None or feature_156 < 0.08935625:
            if feature_117 is None or feature_117 < 0.7872367:
                if feature_146 < 1.9068625:
                    prediction[31] += -0.016054057
                else:
                    prediction[31] += 0.13509984
            else:
                if feature_143 < -1.810225:
                    prediction[31] += 0.06322172
                else:
                    prediction[31] += -0.08322642
        else:
            if feature_36 is not None and feature_36 < -2.037782:
                prediction[31] += 0.2000377
            else:
                if feature_72 < -0.7320375:
                    prediction[31] += 0.057017464
                else:
                    prediction[31] += -0.004371264
    else:
        if feature_148 is not None and feature_148 < -1.8636758:
            prediction[31] += 0.19155896
        else:
            if feature_156 is not None and feature_156 < -1.4304336:
                if avg_transaction_amount < 110.81:
                    prediction[31] += 0.0028010528
                else:
                    prediction[31] += 0.27969742
            else:
                if feature_141 < 1.226189:
                    prediction[31] += -0.006842469
                else:
                    prediction[31] += 0.11068711

# ===== Tree 32 =====
prediction[32] = 0
if feature_139 is None or feature_139 < 0.35349062:
    if feature_88 is None or feature_88 < 2.013552:
        if feature_43 is not None and feature_43 < -0.4289746:
            if monthly_expenses is not None and monthly_expenses < 1105.6168:
                if debt_to_income_ratio < 0.325:
                    prediction[32] += 0.22598064
                else:
                    prediction[32] += 0.048946943
            else:
                if feature_104 < -1.8818188:
                    prediction[32] += 0.2150376
                else:
                    prediction[32] += -0.021278901
        else:
            if num_transactions is None or num_transactions < 39.0:
                if feature_118 < -2.419125:
                    prediction[32] += 0.14868568
                else:
                    prediction[32] += -0.040971193
            else:
                if feature_169 < 1.2098672:
                    prediction[32] += 0.010676279
                else:
                    prediction[32] += 0.22213027
    else:
        if feature_161 < 0.51055354:
            prediction[32] += 0.21406873
        else:
            prediction[32] += -0.06965124
else:
    if feature_7 is None or feature_7 < 0.47065273:
        if feature_4 is not None and feature_4 < -0.20375077:
            if feature_166 is None or feature_166 < 1.5025907:
                if feature_75 < 1.850725:
                    prediction[32] += -0.061097078
                else:
                    prediction[32] += 0.095850915
            else:
                prediction[32] += 0.15097703
        else:
            if feature_147 is not None and feature_147 < -1.5624586:
                if account_type in ('Checking', 'Loan'):
                    prediction[32] += 0.014313681
                else:
                    if account_type in ('Credit', 'Savings'):
                        prediction[32] += 0.35357523
            else:
                if feature_38 < -1.3114016:
                    prediction[32] += 0.13911334
                else:
                    prediction[32] += -0.006014989
    else:
        if feature_132 is not None and feature_132 < -1.2516725:
            if feature_24 is None or feature_24 < 0.75549376:
                if feature_72 < -0.40727186:
                    prediction[32] += 0.23317266
                else:
                    prediction[32] += -0.0521924
            else:
                prediction[32] += 0.36407405
        else:
            if feature_48 is None or feature_48 < 0.6801727:
                if feature_57 < -1.2598094:
                    prediction[32] += 0.17378327
                else:
                    prediction[32] += -0.01893013
            else:
                if credit_score < 422.5:
                    prediction[32] += 0.32248265
                else:
                    prediction[32] += 0.055049926

# ===== Tree 33 =====
prediction[33] = 0
if feature_157 is not None and feature_157 < -2.50021:
    prediction[33] += 0.13430007
else:
    if feature_73 is not None and feature_73 < -1.5996281:
        if feature_126 is None or feature_126 < 1.0964719:
            if feature_38 is None or feature_38 < 0.91176873:
                if feature_2 < -1.2943547:
                    prediction[33] += -0.12146239
                else:
                    prediction[33] += -0.113280036
            else:
                prediction[33] += 0.025716335
        else:
            prediction[33] += 0.071501575
    else:
        if feature_164 is not None and feature_164 < -0.8475469:
            if feature_73 is None or feature_73 < 1.8889265:
                if feature_137 < -1.8647625:
                    prediction[33] += 0.10889505
                else:
                    prediction[33] += -0.04246456
            else:
                prediction[33] += 0.12977481
        else:
            if feature_91 is None or feature_91 < 2.2804875:
                if feature_11 < -1.4514875:
                    prediction[33] += 0.055915363
                else:
                    prediction[33] += 0.0010948548
            else:
                prediction[33] += 0.1666999

# ===== Tree 34 =====
prediction[34] = 0
if feature_163 is not None and feature_163 < -1.4742724:
    if feature_147 is not None and feature_147 < -1.5484469:
        prediction[34] += 0.06530065
    else:
        if feature_113 is None or feature_113 < 1.341966:
            if feature_145 is not None and feature_145 < -1.5870492:
                prediction[34] += 0.034292787
            else:
                if feature_80 < -1.2408594:
                    prediction[34] += -0.11451256
                else:
                    prediction[34] += -0.10950888
        else:
            prediction[34] += 0.07544035
else:
    if feature_160 is not None and feature_160 < -1.316387:
        if feature_13 is not None and feature_13 < -1.1980426:
            if income < 51040.35:
                prediction[34] += 0.15665978
            else:
                prediction[34] += -0.06581349
        else:
            if feature_152 is None or feature_152 < 1.4345492:
                if feature_112 < -1.40745:
                    prediction[34] += 0.048711885
                else:
                    prediction[34] += -0.10229472
            else:
                prediction[34] += 0.06557183
    else:
        if feature_136 is None or feature_136 < 0.6429625:
            if feature_155 is None or feature_155 < 0.909107:
                if feature_130 < 0.10793438:
                    prediction[34] += -0.0010894884
                else:
                    prediction[34] += 0.0516927
            else:
                if feature_104 < 1.79745:
                    prediction[34] += -0.03550545
                else:
                    prediction[34] += 0.12277018
        else:
            if feature_127 is not None and feature_127 < -1.6976594:
                if feature_115 < 0.1125875:
                    prediction[34] += 0.2388454
                else:
                    prediction[34] += -0.034500364
            else:
                if feature_118 < 1.8676203:
                    prediction[34] += -0.037259534
                else:
                    prediction[34] += 0.14245288

# ===== Tree 35 =====
prediction[35] = 0
if feature_176 is None or feature_176 < 2.6464612:
    if feature_24 is not None and feature_24 < -2.2658312:
        if feature_25 < 0.027659375:
            prediction[35] += -0.06091258
        else:
            prediction[35] += 0.20694257
    else:
        if feature_175 is None or feature_175 < 2.046153:
            if feature_5 is not None and feature_5 < -1.0930625:
                if feature_149 < 1.8718601:
                    prediction[35] += -0.047700707
                else:
                    prediction[35] += 0.14114618
            else:
                if feature_146 < -2.4168282:
                    prediction[35] += 0.1541381
                else:
                    prediction[35] += -0.0012168657
        else:
            if feature_69 is not None and feature_69 < -0.40954375:
                if feature_94 < -0.14314374:
                    prediction[35] += 0.05630798
                else:
                    prediction[35] += 0.20610036
            else:
                if checking_balance < 2691.6409:
                    prediction[35] += 0.11810046
                else:
                    prediction[35] += -0.11899557
else:
    prediction[35] += 0.13128063

# ===== Tree 36 =====
prediction[36] = 0
if feature_116 is None or feature_116 < 2.3175097:
    if feature_101 is None or feature_101 < 0.13274765:
        if feature_10 is not None and feature_10 < -1.3077352:
            if credit_score is None or credit_score < 805.5:
                if feature_173 < -1.2648844:
                    prediction[36] += 0.04596718
                else:
                    prediction[36] += -0.0985231
            else:
                prediction[36] += 0.13660397
        else:
            if feature_96 is None or feature_96 < 1.1847156:
                if feature_85 < -2.1430063:
                    prediction[36] += 0.14369878
                else:
                    prediction[36] += 0.005660845
            else:
                if feature_84 < 0.44965:
                    prediction[36] += 0.01500234
                else:
                    prediction[36] += 0.16913144
    else:
        if feature_8 is None or feature_8 < 0.34464374:
            if feature_104 is None or feature_104 < 1.7586156:
                if feature_87 < 1.6149875:
                    prediction[36] += -0.014414151
                else:
                    prediction[36] += 0.10517619
            else:
                if feature_120 < 0.58469844:
                    prediction[36] += 0.023429668
                else:
                    prediction[36] += 0.26362026
        else:
            if feature_118 is None or feature_118 < 0.61423594:
                if feature_154 < -1.6909204:
                    prediction[36] += 0.08175362
                else:
                    prediction[36] += -0.082847096
            else:
                if feature_121 < 1.0263938:
                    prediction[36] += -0.022516368
                else:
                    prediction[36] += 0.129758
else:
    if feature_153 < -0.38580078:
        prediction[36] += -0.06505059
    else:
        prediction[36] += 0.18703851

# ===== Tree 37 =====
prediction[37] = 0
if feature_86 is None or feature_86 < 1.7749654:
    if income is None or income < 81422.586:
        if feature_146 is None or feature_146 < 2.6730156:
            if feature_79 is not None and feature_79 < -0.94069064:
                if feature_63 < 0.7945875:
                    prediction[37] += 0.0074868673
                else:
                    prediction[37] += 0.10537336
            else:
                if feature_60 < -2.3424625:
                    prediction[37] += 0.11058302
                else:
                    prediction[37] += -0.0085472595
        else:
            prediction[37] += 0.14904055
    else:
        if avg_transaction_amount is not None and avg_transaction_amount < 77.38676:
            prediction[37] += -0.056840252
        else:
            if feature_170 < -0.19973437:
                prediction[37] += 0.031458456
            else:
                prediction[37] += 0.20341158
else:
    if feature_127 is None or feature_127 < 0.92235315:
        if annual_spending is None or annual_spending < 26047.799:
            if feature_77 is not None and feature_77 < -0.5059797:
                prediction[37] += -0.11848606
            else:
                if account_type in ('Loan',):
                    prediction[37] += -0.11693519
                else:
                    if account_type in ('Checking', 'Credit', 'Savings'):
                        prediction[37] += -0.1115895
        else:
            prediction[37] += -0.035394013
    else:
        prediction[37] += 0.06707993

# ===== Tree 38 =====
prediction[38] = 0
if feature_50 is None or feature_50 < 2.2807307:
    if feature_111 is not None and feature_111 < -1.2156795:
        if feature_149 is None or feature_149 < 1.533037:
            if feature_9 is None or feature_9 < 0.7302297:
                if feature_60 < -1.3033937:
                    prediction[38] += 0.022220997
                else:
                    prediction[38] += -0.09919813
            else:
                if feature_66 < 0.70269376:
                    prediction[38] += -0.0553221
                else:
                    prediction[38] += 0.1916418
        else:
            prediction[38] += 0.15976648
    else:
        if feature_81 is not None and feature_81 < -0.60965705:
            if feature_46 is not None and feature_46 < -1.9832687:
                prediction[38] += 0.18422128
            else:
                if feature_151 < -1.6851562:
                    prediction[38] += 0.14572284
                else:
                    prediction[38] += 0.014867209
        else:
            if feature_66 is None or feature_66 < 0.25904375:
                if feature_72 < 1.277236:
                    prediction[38] += 0.01709341
                else:
                    prediction[38] += -0.08960348
            else:
                if feature_3 < -1.9615968:
                    prediction[38] += 0.11006785
                else:
                    prediction[38] += -0.03989171
else:
    if feature_117 < 0.025158202:
        prediction[38] += -0.08497704
    else:
        prediction[38] += 0.21693268

# ===== Tree 39 =====
prediction[39] = 0
if years_with_bank is not None and years_with_bank < 1.5:
    if feature_157 is None or feature_157 < 0.31725392:
        if feature_8 is not None and feature_8 < -0.45253828:
            if feature_175 is None or feature_175 < 0.30169532:
                if feature_44 < -0.78775:
                    prediction[39] += 0.0677109
                else:
                    prediction[39] += -0.114734866
            else:
                prediction[39] += 0.1878578
        else:
            if annual_spending is not None and annual_spending < 16819.885:
                prediction[39] += 0.046366174
            else:
                if feature_7 < 0.49815312:
                    prediction[39] += -0.11203386
                else:
                    prediction[39] += -0.11943298
    else:
        if feature_50 is None or feature_50 < 0.7950004:
            if feature_16 is not None and feature_16 < -0.2507703:
                prediction[39] += 0.064274244
            else:
                if feature_166 < 0.12897968:
                    prediction[39] += 0.16601098
                else:
                    prediction[39] += 0.3486154
        else:
            prediction[39] += -0.111504786
else:
    if feature_41 is not None and feature_41 < -0.048166603:
        if feature_95 is not None and feature_95 < -1.649125:
            if feature_99 is None or feature_99 < 0.94124216:
                if feature_54 < 0.5332219:
                    prediction[39] += -0.07687345
                else:
                    prediction[39] += 0.1559191
            else:
                prediction[39] += 0.28182372
        else:
            if feature_147 is not None and feature_147 < -1.9227438:
                if feature_66 < 0.14944375:
                    prediction[39] += 0.0009535302
                else:
                    prediction[39] += 0.2211237
            else:
                if income < 83335.78:
                    prediction[39] += -0.033830028
                else:
                    prediction[39] += 0.10035451
    else:
        if annual_spending is not None and annual_spending < 17757.025:
            if feature_154 is None or feature_154 < 1.4606:
                if loan_amount < 23253.389:
                    prediction[39] += -0.049578913
                else:
                    prediction[39] += 0.11636077
            else:
                if feature_176 < 0.14077343:
                    prediction[39] += -0.062447306
                else:
                    prediction[39] += 0.21156037
        else:
            if feature_130 is not None and feature_130 < -2.1168203:
                prediction[39] += 0.21251653
            else:
                if feature_123 < 1.4125141:
                    prediction[39] += 0.013114504
                else:
                    prediction[39] += 0.10929409

# ===== Tree 40 =====
prediction[40] = 0
if feature_4 is not None and feature_4 < -0.4428656:
    if feature_151 is None or feature_151 < 1.0692465:
        if feature_167 is None or feature_167 < 1.1445688:
            if feature_55 is None or feature_55 < 2.122925:
                if feature_18 < 0.9596422:
                    prediction[40] += -0.058158655
                else:
                    prediction[40] += 0.015701465
            else:
                prediction[40] += 0.12764624
        else:
            if feature_34 is not None and feature_34 < -0.65971214:
                prediction[40] += 0.18570182
            else:
                if feature_63 < -0.97345:
                    prediction[40] += 0.12314821
                else:
                    prediction[40] += -0.058520798
    else:
        if feature_138 is not None and feature_138 < -0.52107185:
            if feature_38 < -0.26853594:
                prediction[40] += 0.034665022
            else:
                prediction[40] += 0.28006014
        else:
            if feature_88 is None or feature_88 < 1.0328547:
                if feature_51 < -1.235175:
                    prediction[40] += 0.092284046
                else:
                    prediction[40] += -0.08524798
            else:
                prediction[40] += 0.114021644
else:
    if feature_16 is None or feature_16 < 2.3691146:
        if debt_to_income_ratio is not None and debt_to_income_ratio < 0.12460937:
            if feature_56 is None or feature_56 < 0.41667423:
                if feature_19 < -0.23163125:
                    prediction[40] += 0.15372527
                else:
                    prediction[40] += -0.11235255
            else:
                prediction[40] += 0.23013842
        else:
            if feature_93 is None or feature_93 < 2.5423985:
                if feature_44 < -0.048784375:
                    prediction[40] += 0.02055787
                else:
                    prediction[40] += -0.016128754
            else:
                prediction[40] += 0.15215378
    else:
        prediction[40] += 0.14377408

# ===== Tree 41 =====
prediction[41] = 0
if feature_150 is not None and feature_150 < -0.07478574:
    if feature_2 is None or feature_2 < 1.7033691:
        if feature_22 is not None and feature_22 < -1.3051828:
            if feature_127 is not None and feature_127 < -1.0167778:
                prediction[41] += 0.23522453
            else:
                if feature_21 < -0.47297657:
                    prediction[41] += 0.13701764
                else:
                    prediction[41] += -0.06137756
        else:
            if feature_85 is not None and feature_85 < -2.272509:
                prediction[41] += 0.16710395
            else:
                if feature_95 < -1.649125:
                    prediction[41] += 0.07110806
                else:
                    prediction[41] += -0.03762846
    else:
        if feature_96 is not None and feature_96 < -0.5518195:
            prediction[41] += 0.22830096
        else:
            if feature_105 is None or feature_105 < 0.16573516:
                if feature_95 < -0.277425:
                    prediction[41] += -0.11168077
                else:
                    prediction[41] += -0.116551496
            else:
                prediction[41] += 0.13473324
else:
    if feature_73 is not None and feature_73 < -0.60789764:
        if feature_121 is not None and feature_121 < -1.8831472:
            prediction[41] += 0.11322558
        else:
            if feature_56 is not None and feature_56 < -1.6589445:
                prediction[41] += 0.1368436
            else:
                if feature_123 < 1.7685015:
                    prediction[41] += -0.060116433
                else:
                    prediction[41] += 0.07370203
    else:
        if feature_65 is None or feature_65 < 2.016347:
            if feature_146 is not None and feature_146 < -1.0425704:
                if feature_90 < 1.1270813:
                    prediction[41] += -0.07957824
                else:
                    prediction[41] += 0.12817632
            else:
                if feature_112 < -1.4065094:
                    prediction[41] += 0.114971414
                else:
                    prediction[41] += 0.019774627
        else:
            prediction[41] += 0.12796688

# ===== Tree 42 =====
prediction[42] = 0
if feature_139 is None or feature_139 < 0.35349062:
    if feature_88 is None or feature_88 < 2.013552:
        if feature_95 is not None and feature_95 < -2.2654274:
            prediction[42] += 0.14824472
        else:
            if feature_43 is not None and feature_43 < -0.24341719:
                if monthly_expenses < 501.26843:
                    prediction[42] += 0.16805626
                else:
                    prediction[42] += 0.0004804792
            else:
                if feature_172 < 1.90065:
                    prediction[42] += -0.034132585
                else:
                    prediction[42] += 0.13110055
    else:
        if feature_150 is None or feature_150 < 0.48069337:
            if feature_142 < -0.14733282:
                prediction[42] += 0.105969205
            else:
                prediction[42] += -0.114824764
        else:
            prediction[42] += 0.208797
else:
    if feature_7 is None or feature_7 < 0.47065273:
        if feature_172 is None or feature_172 < 0.19549687:
            if feature_134 is None or feature_134 < 1.5375671:
                if feature_74 < 1.44505:
                    prediction[42] += -0.0061344095
                else:
                    prediction[42] += 0.11358223
            else:
                prediction[42] += 0.2195345
        else:
            if feature_46 is None or feature_46 < 1.5520304:
                if feature_61 < -1.4737062:
                    prediction[42] += 0.10953896
                else:
                    prediction[42] += -0.06259873
            else:
                prediction[42] += 0.1672796
    else:
        if feature_132 is not None and feature_132 < -1.1870797:
            if feature_138 < 0.127:
                prediction[42] += 0.24441797
            else:
                prediction[42] += 0.033624332
        else:
            if feature_76 is None or feature_76 < 0.36419845:
                if feature_10 < -0.26315936:
                    prediction[42] += -0.038186923
                else:
                    prediction[42] += 0.10208514
            else:
                if feature_47 < 1.2929094:
                    prediction[42] += -0.093573846
                else:
                    prediction[42] += 0.1587294

# ===== Tree 43 =====
prediction[43] = 0
if feature_73 is None or feature_73 < 2.6931481:
    if feature_156 is not None and feature_156 < -2.4067726:
        if feature_113 < -0.3229703:
            prediction[43] += -0.069904126
        else:
            prediction[43] += 0.1985325
    else:
        if feature_156 is None or feature_156 < 0.002767256:
            if feature_30 is not None and feature_30 < -0.40935078:
                if feature_140 < 0.41779688:
                    prediction[43] += 0.04151989
                else:
                    prediction[43] += -0.044733286
            else:
                if feature_23 < 0.9584375:
                    prediction[43] += -0.046586778
                else:
                    prediction[43] += 0.033933844
        else:
            if feature_49 is not None and feature_49 < -0.8506109:
                if feature_109 < 1.5152093:
                    prediction[43] += -0.052206714
                else:
                    prediction[43] += 0.086567804
            else:
                if feature_92 < -2.088975:
                    prediction[43] += 0.13103744
                else:
                    prediction[43] += 0.01564327
else:
    prediction[43] += 0.104617104

# ===== Tree 44 =====
prediction[44] = 0
if feature_110 is not None and feature_110 < -1.3183359:
    if feature_68 is None or feature_68 < 1.2039746:
        if feature_146 is not None and feature_146 < -1.7796:
            prediction[44] += 0.09893472
        else:
            if feature_83 is None or feature_83 < 1.525264:
                if feature_14 < -1.36085:
                    prediction[44] += 0.02056098
                else:
                    prediction[44] += -0.1027102
            else:
                prediction[44] += 0.06743985
    else:
        if feature_79 < 0.30869493:
            prediction[44] += -0.03378217
        else:
            prediction[44] += 0.18121393
else:
    if feature_98 is not None and feature_98 < -0.18619102:
        if feature_66 is not None and feature_66 < -2.2223883:
            prediction[44] += 0.15810885
        else:
            if feature_141 is None or feature_141 < 0.74935:
                if feature_30 < -0.11287188:
                    prediction[44] += -0.000497003
                else:
                    prediction[44] += -0.054833833
            else:
                if feature_93 < 0.24855:
                    prediction[44] += 0.0729715
                else:
                    prediction[44] += -0.05972607
    else:
        if feature_110 is not None and feature_110 < -1.2758563:
            prediction[44] += 0.15837708
        else:
            if loan_amount is None or loan_amount < 26148.7:
                if feature_46 < 0.737225:
                    prediction[44] += 0.022311658
                else:
                    prediction[44] += -0.032242134
            else:
                prediction[44] += 0.13695693

# ===== Tree 45 =====
prediction[45] = 0
if feature_10 is None or feature_10 < 1.4132899:
    if feature_65 is not None and feature_65 < -2.5889626:
        prediction[45] += 0.14853741
    else:
        if feature_107 is None or feature_107 < 1.934968:
            if num_transactions is None or num_transactions < 37.5:
                if feature_121 < -0.9297875:
                    prediction[45] += 0.027001826
                else:
                    prediction[45] += -0.011819816
            else:
                if feature_2 < 1.5550109:
                    prediction[45] += 0.022822892
                else:
                    prediction[45] += 0.21593896
        else:
            if feature_95 is None or feature_95 < 0.6229344:
                if feature_26 < -0.01333125:
                    prediction[45] += 0.115196355
                else:
                    prediction[45] += -0.110657364
            else:
                prediction[45] += 0.18786998
else:
    if feature_17 is not None and feature_17 < -1.5469109:
        prediction[45] += 0.12577966
    else:
        if feature_142 is None or feature_142 < 1.6519533:
            if feature_22 is not None and feature_22 < -1.445825:
                prediction[45] += 0.07942287
            else:
                if feature_60 < -1.4765797:
                    prediction[45] += 0.045677148
                else:
                    prediction[45] += -0.100634076
        else:
            prediction[45] += 0.089088365

# ===== Tree 46 =====
prediction[46] = 0
if feature_157 is not None and feature_157 < -2.50021:
    prediction[46] += 0.10664774
else:
    if feature_114 is None or feature_114 < 2.0090313:
        if feature_138 is not None and feature_138 < -0.96632653:
            if feature_37 is not None and feature_37 < -0.13163126:
                if employment_length < 4.0:
                    prediction[46] += 0.15654501
                else:
                    prediction[46] += 0.0010244746
            else:
                if feature_129 < -1.758182:
                    prediction[46] += 0.07906444
                else:
                    prediction[46] += -0.08015987
        else:
            if feature_31 is not None and feature_31 < -2.0723562:
                if feature_117 < -0.0117875:
                    prediction[46] += -0.11571837
                else:
                    prediction[46] += 0.14880177
            else:
                if feature_76 < -1.1121266:
                    prediction[46] += 0.038354784
                else:
                    prediction[46] += -0.0018273013
    else:
        if feature_50 is not None and feature_50 < -0.93196505:
            prediction[46] += 0.03413505
        else:
            if feature_166 is not None and feature_166 < -0.36369687:
                prediction[46] += -0.117848575
            else:
                if feature_101 < -0.83340627:
                    prediction[46] += -0.11426499
                else:
                    prediction[46] += -0.10971703

# ===== Tree 47 =====
prediction[47] = 0
if feature_139 is not None and feature_139 < -1.3323828:
    if feature_172 is not None and feature_172 < -1.5834836:
        prediction[47] += 0.1386766
    else:
        if feature_71 is not None and feature_71 < -1.3595968:
            if feature_97 < -0.2027539:
                prediction[47] += 0.19597562
            else:
                prediction[47] += -0.10981521
        else:
            if feature_20 is not None and feature_20 < -1.120361:
                if feature_93 < -0.70921564:
                    prediction[47] += 0.16734794
                else:
                    prediction[47] += -0.07302959
            else:
                if feature_67 < -0.9199687:
                    prediction[47] += -0.0049056206
                else:
                    prediction[47] += -0.11332535
else:
    if savings_balance is None or savings_balance < 10118.62:
        if feature_28 is None or feature_28 < 2.237675:
            if feature_154 is not None and feature_154 < -0.41425:
                if feature_41 < -1.5114657:
                    prediction[47] += 0.06262089
                else:
                    prediction[47] += -0.060737755
            else:
                if feature_131 < -0.14881407:
                    prediction[47] += -0.03785503
                else:
                    prediction[47] += 0.027183881
        else:
            prediction[47] += 0.16083647
    else:
        if feature_66 is not None and feature_66 < -0.28807187:
            if feature_167 is None or feature_167 < 1.1562836:
                if feature_96 < 1.2196:
                    prediction[47] += 0.01364223
                else:
                    prediction[47] += 0.14141957
            else:
                if feature_170 < 0.51635784:
                    prediction[47] += 0.058010153
                else:
                    prediction[47] += 0.20523463
        else:
            if feature_1 is None or feature_1 < 1.5351235:
                if feature_141 < -1.1628125:
                    prediction[47] += 0.06214043
                else:
                    prediction[47] += -0.025529575
            else:
                if feature_136 < -0.41225156:
                    prediction[47] += 0.251721
                else:
                    prediction[47] += 0.00941626

# ===== Tree 48 =====
prediction[48] = 0
if feature_116 is None or feature_116 < 2.3175097:
    if feature_20 is not None and feature_20 < -0.3103367:
        if feature_31 is None or feature_31 < 1.2441676:
            if feature_107 is not None and feature_107 < -2.0415564:
                prediction[48] += 0.1382041
            else:
                if feature_107 < 1.9253747:
                    prediction[48] += -0.03630773
                else:
                    prediction[48] += 0.101837404
        else:
            if feature_12 is None or feature_12 < 0.9612641:
                if feature_66 < -1.0741531:
                    prediction[48] += 0.17709076
                else:
                    prediction[48] += -0.020548474
            else:
                prediction[48] += 0.18981925
    else:
        if feature_10 is not None and feature_10 < -0.52158594:
            if feature_20 is not None and feature_20 < -0.27895233:
                prediction[48] += 0.15257315
            else:
                if feature_83 < 1.9262172:
                    prediction[48] += -0.040818416
                else:
                    prediction[48] += 0.122108504
        else:
            if feature_105 is None or feature_105 < 0.061565626:
                if feature_76 < -1.1293172:
                    prediction[48] += 0.067783825
                else:
                    prediction[48] += -0.01898395
            else:
                if feature_97 < 0.36197188:
                    prediction[48] += 0.07036202
                else:
                    prediction[48] += -0.0037683335
else:
    if feature_121 < 0.07037969:
        prediction[48] += 0.1553257
    else:
        prediction[48] += -0.113879055

# ===== Tree 49 =====
prediction[49] = 0
if feature_175 is None or feature_175 < 2.053165:
    if feature_24 is not None and feature_24 < -2.2658312:
        if feature_59 < 0.09567188:
            prediction[49] += 0.18190722
        else:
            prediction[49] += -0.040762138
    else:
        if feature_56 is not None and feature_56 < -1.8648473:
            if feature_112 is not None and feature_112 < -0.6761828:
                prediction[49] += 0.19799133
            else:
                if feature_82 < 0.8813406:
                    prediction[49] += -0.033386122
                else:
                    prediction[49] += 0.16897555
        else:
            if feature_105 is not None and feature_105 < -0.97512186:
                if feature_112 < -1.1872375:
                    prediction[49] += 0.050385363
                else:
                    prediction[49] += -0.049523182
            else:
                if feature_166 < -0.855075:
                    prediction[49] += 0.030270405
                else:
                    prediction[49] += -0.00787091
else:
    if feature_90 is not None and feature_90 < -0.55544764:
        prediction[49] += -0.081941396
    else:
        if feature_149 < -0.21860391:
            prediction[49] += -0.002540525
        else:
            prediction[49] += 0.15358952

# ===== Tree 50 =====
prediction[50] = 0
if feature_18 is None or feature_18 < 0.15020645:
    if feature_54 is not None and feature_54 < -0.9051156:
        if feature_5 is None or feature_5 < 0.8305293:
            if feature_164 is None or feature_164 < 1.616775:
                if feature_28 < -0.9210656:
                    prediction[50] += 0.010901448
                else:
                    prediction[50] += -0.09707083
            else:
                prediction[50] += 0.108933456
        else:
            if feature_143 is None or feature_143 < 0.4250219:
                if feature_35 < -0.13985938:
                    prediction[50] += 0.049207013
                else:
                    prediction[50] += -0.112494156
            else:
                prediction[50] += 0.15575573
    else:
        if feature_98 is None or feature_98 < 0.31404883:
            if feature_75 is not None and feature_75 < -1.7889086:
                prediction[50] += 0.1495063
            else:
                if feature_22 < -0.9403125:
                    prediction[50] += 0.049923334
                else:
                    prediction[50] += -0.019321464
        else:
            if feature_88 is not None and feature_88 < -0.945525:
                if feature_42 < -1.238225:
                    prediction[50] += 0.063544884
                else:
                    prediction[50] += -0.11315051
            else:
                if feature_25 < -0.71962655:
                    prediction[50] += 0.1185069
                else:
                    prediction[50] += 0.038969997
else:
    if feature_26 is not None and feature_26 < -2.3912723:
        prediction[50] += 0.1484091
    else:
        if feature_52 is not None and feature_52 < -2.2367196:
            prediction[50] += 0.09958704
        else:
            if feature_150 is None or feature_150 < 1.5632539:
                if feature_65 < -2.2243626:
                    prediction[50] += 0.09608354
                else:
                    prediction[50] += -0.028565686
            else:
                if feature_112 < -0.31375313:
                    prediction[50] += 0.15225334
                else:
                    prediction[50] += -0.022403609

# ===== Final Prediction =====
total_prediction = sum(prediction[1:])
preds2 = total_prediction + (-1.7346010553881064)
EXP1 = EXP(19)
lnEXP2 = EXP(preds2)
preds2 = 1 / (1 + EXP1)
preds1 = 1 - preds2
temp_score = 28.8539025 * LOG((1 - preds1) / preds1) + 133.5614381
