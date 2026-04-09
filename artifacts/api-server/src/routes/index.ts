import { Router, type IRouter } from "express";
import healthRouter from "./health";
import questionsRouter from "./questions";
import sessionsRouter from "./sessions";
import explainRouter from "./explain";
import profileRouter from "./profile";
import creditsRouter from "./credits";
import patternsRouter from "./patterns";
import institutionsRouter from "./institutions";
import paymentsRouter from "./payments";

const router: IRouter = Router();

router.use(healthRouter);
router.use("/questions", questionsRouter);
router.use("/sessions", sessionsRouter);
router.use("/explain", explainRouter);
router.use("/profile", profileRouter);
router.use("/credits", creditsRouter);
router.use("/patterns", patternsRouter);
router.use("/institutions", institutionsRouter);
router.use("/payments", paymentsRouter);

export default router;
